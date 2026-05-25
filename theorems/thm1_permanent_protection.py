# Estimated runtime: <1 second
"""Theorem 2 verification: DFS permanently protects quantum work advantage."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from core.ergotropy import quantum_work_advantage
from core.noise import collective_dephase, magnetization_values

def verify_permanent_protection():
    """Verify that DFS-encoded singlet DW never decays under collective dephasing."""
    # 2-qubit singlet: (|01> - |10>)/sqrt(2)
    H = np.array([0.0, 0.5, 0.5, 1.0])
    m_vals = np.array([2, 0, 0, -2])
    gamma = 0.01

    rho_singlet = np.zeros((4, 4), complex)
    rho_singlet[1, 1] = 0.5
    rho_singlet[2, 2] = 0.5
    rho_singlet[1, 2] = -0.5
    rho_singlet[2, 1] = -0.5

    dw_initial = quantum_work_advantage(rho_singlet, H)

    # Test at very long times
    test_times = [0, 100, 1000, 10000, 100000]
    results = []
    for t in test_times:
        rho_t = collective_dephase(rho_singlet, t, m_vals, gamma)
        dw_t = quantum_work_advantage(rho_t, H)
        results.append((t, dw_t))

    # All should equal initial
    all_pass = all(abs(dw - dw_initial) < 1e-6 for _, dw in results)

    print("Theorem 2: DFS Permanent Protection")
    print("=" * 50)
    print(f"Initial DW = {dw_initial:.6f}")
    for t, dw in results:
        status = "PASS" if abs(dw - dw_initial) < 1e-6 else "FAIL"
        print(f"  t={t:>7d}: DW={dw:.6f} [{status}]")
    print(f"\nVerdict: {'ALL PASS' if all_pass else 'FAILED'}")
    return all_pass


if __name__ == '__main__':
    success = verify_permanent_protection()
    sys.exit(0 if success else 1)
