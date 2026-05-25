# Estimated runtime: <1 second
"""Theorem 3 verification: universal gamma_d/2 decay rate for equal superpositions."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from core.ergotropy import quantum_work_advantage


def verify_gamma_half():
    """Verify alpha=0.5 scaling (=> rate = gamma_d/2) for N=3,4,5 level systems."""
    results = []
    for N in [3, 4, 5]:
        H_diag = np.array([0.5 * k for k in range(N)])
        p = np.ones(N) / N
        r0 = 1.0 / N

        def dw_at_scale(s):
            rho = np.diag(p.astype(complex))
            c = r0 * np.sqrt(s)
            for i in range(N):
                for j in range(i + 1, N):
                    rho[i, j] = c
                    rho[j, i] = c
            evals = np.linalg.eigvalsh(rho)
            if evals.min() < -1e-8:
                return 0.0
            return quantum_work_advantage(rho, H_diag)

        dw1 = dw_at_scale(0.01)
        dw2 = dw_at_scale(0.1)
        if dw1 > 1e-15 and dw2 > 1e-15:
            alpha = (np.log(dw2) - np.log(dw1)) / (np.log(0.1) - np.log(0.01))
        else:
            alpha = float('nan')

        ok = abs(alpha - 0.5) < 0.02
        results.append((N, alpha, ok))

    print("Theorem 3: Universal gamma_d/2 Bound (alpha=0.5)")
    print("=" * 50)
    all_pass = True
    for N, alpha, ok in results:
        status = "PASS" if ok else "FAIL"
        print(f"  N={N}: alpha={alpha:.4f} [expected 0.5000] [{status}]")
        if not ok:
            all_pass = False
    print(f"\nVerdict: {'ALL PASS' if all_pass else 'FAILED'}")
    return all_pass


if __name__ == '__main__':
    success = verify_gamma_half()
    sys.exit(0 if success else 1)
