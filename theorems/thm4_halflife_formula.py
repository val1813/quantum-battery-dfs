# Estimated runtime: ~2 seconds (half-life scan over 50k steps per f)
"""Theorem 5 verification: half-life formula tau = ln2 / [4*(1-f)*gamma]."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from core.ergotropy import quantum_work_advantage
from core.noise import partial_collective_dephase_2qubit


def verify_halflife():
    """Verify tau formula for multiple f values."""
    H2 = np.array([0.0, 0.5, 0.5, 1.0])
    gamma = 0.01

    # Singlet state
    rho_s = np.zeros((4, 4), complex)
    rho_s[1, 1] = 0.5
    rho_s[2, 2] = 0.5
    rho_s[1, 2] = -0.5
    rho_s[2, 1] = -0.5

    dw0 = quantum_work_advantage(rho_s, H2)
    half_target = dw0 / 2

    results = []
    for f in [0.99, 0.95, 0.9, 0.8]:
        tau_analytic = np.log(2) / (4 * (1 - f) * gamma)

        # Find numeric half-life by scanning
        tau_numeric = None
        for t in range(1, 50000):
            rho_t = partial_collective_dephase_2qubit(rho_s, t, f, gamma)
            dw_t = quantum_work_advantage(rho_t, H2)
            if dw_t < half_target:
                tau_numeric = t
                break

        if tau_numeric is not None:
            error = abs(tau_analytic - tau_numeric) / tau_analytic
            ok = error < 0.02
        else:
            error = float('inf')
            ok = False

        results.append((f, tau_analytic, tau_numeric, error, ok))

    print("Theorem 5: Half-Life Formula")
    print("=" * 50)
    all_pass = True
    for f, ta, tn, err, ok in results:
        tn_str = str(tn) if tn else "N/A"
        status = "PASS" if ok else "FAIL"
        print(f"  f={f}: tau_analytic={ta:.0f}, tau_numeric={tn_str}, "
              f"error={err:.3f} [{status}]")
        if not ok:
            all_pass = False
    print(f"\nVerdict: {'ALL PASS' if all_pass else 'FAILED'}")
    return all_pass


if __name__ == '__main__':
    success = verify_halflife()
    sys.exit(0 if success else 1)
