# Estimated runtime: <1 second
"""Theorem 4 verification: three-layer decomposition of DW(t)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from core.ergotropy import quantum_work_advantage
from core.noise import collective_dephase


def verify_three_layer():
    """Verify three-layer decomposition for 3-qubit system with DFS + non-DFS."""
    m3q = np.array([3, 1, 1, -1, 1, -1, -1, -3])
    H3q = np.array([0.0, 0.5, 0.5, 1.0, 0.5, 1.0, 1.0, 1.5])
    gamma = 0.005
    dfs_idx = [1, 2, 4]

    # State: 80% DFS + 10% |000> + cross coherence
    rho0 = np.zeros((8, 8), complex)
    for i in dfs_idx:
        for j in dfs_idx:
            rho0[i, j] = 1.0 / 3
    rho0[0, 0] = 0.1
    rho0[0, 1] = 0.05
    rho0[1, 0] = 0.05
    rho0 /= np.trace(rho0).real

    # Compute DW at multiple times
    times = np.linspace(0, 5000, 100)
    dws = [quantum_work_advantage(collective_dephase(rho0, t, m3q, gamma), H3q)
           for t in times]

    # Check: floor exists and is > 0
    floor = min(dws[-5:])
    dw0 = dws[0]
    has_floor = floor > 0.01
    decays = dw0 > floor + 0.001

    # Fit transient to exponential: DW(t) - floor ~ A*exp(-r*t)
    mask = (times > 10) & (np.array(dws) - floor > 1e-6)
    if np.sum(mask) > 5:
        log_resid = np.log(np.array(dws)[mask] - floor)
        coeffs = np.polyfit(times[mask], log_resid, 1)
        r_fit = -coeffs[0]
        A_fit = np.exp(coeffs[1])
        predicted = A_fit * np.exp(-r_fit * times[mask]) + floor
        ss_res = np.sum((np.array(dws)[mask] - predicted)**2)
        ss_tot = np.sum((np.array(dws)[mask] - np.mean(np.array(dws)[mask]))**2)
        r_squared = 1 - ss_res / ss_tot
    else:
        r_squared = 0

    good_fit = r_squared > 0.99

    print("Theorem 4: Three-Layer Decomposition")
    print("=" * 50)
    print(f"  DW(0) = {dw0:.4f}")
    print(f"  DW floor = {floor:.4f}")
    print(f"  Floor > 0: {'PASS' if has_floor else 'FAIL'}")
    print(f"  Decays to floor: {'PASS' if decays else 'FAIL'}")
    print(f"  Single-exp fit R^2 = {r_squared:.6f} [{'PASS' if good_fit else 'FAIL'}]")

    all_pass = has_floor and decays and good_fit
    print(f"\nVerdict: {'ALL PASS' if all_pass else 'FAILED'}")
    return all_pass


if __name__ == '__main__':
    success = verify_three_layer()
    sys.exit(0 if success else 1)
