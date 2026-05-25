# Estimated runtime: <1 second
"""Theorem 6 verification: exact crossover rate gamma_eff(t)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np


def verify_crossover():
    """Verify gamma_eff formula against numerical derivative of DW(t)."""
    omega = 0.5
    gd = 0.002
    delta = 0.1
    c0 = 0.2

    def DW_exact(t):
        u = 4 * c0 * np.exp(-gd * t) / delta**2
        return omega * delta / 2 * (np.sqrt(1 + u) - 1)

    def gamma_eff_analytic(t):
        u = 4 * c0 * np.exp(-gd * t) / delta**2
        return gd / 2 * (1 + 1 / np.sqrt(1 + u))

    def gamma_eff_numeric(t, dt=0.01):
        w1 = DW_exact(t)
        w2 = DW_exact(t + dt)
        if w1 < 1e-20 or w2 < 1e-20:
            return float('nan')
        return -(np.log(w2) - np.log(w1)) / dt

    test_times = [0.1, 100, 500, 1000, 2000]
    results = []
    for t in test_times:
        ga = gamma_eff_analytic(t)
        gn = gamma_eff_numeric(t)
        if not np.isnan(gn) and gn > 0:
            err = abs(ga - gn) / gn
            ok = err < 0.01
        else:
            err = float('nan')
            ok = False
        results.append((t, ga, gn, err, ok))

    # Also verify limits
    u_large = 4 * c0 / delta**2  # t=0
    ge_0 = gd / 2 * (1 + 1 / np.sqrt(1 + u_large))
    limit_low = abs(ge_0 - gd / 2) < gd / 4  # should be close to gd/2

    ge_inf = gd / 2 * (1 + 1 / np.sqrt(1 + 0))  # t->inf, u->0
    limit_high = abs(ge_inf - gd) < gd * 0.01  # should be gd

    print("Theorem 6: Exact Crossover Rate")
    print("=" * 50)
    all_pass = True
    for t, ga, gn, err, ok in results:
        gn_s = f"{gn:.6f}" if not np.isnan(gn) else "NaN"
        status = "PASS" if ok else "FAIL"
        print(f"  t={t:>6.0f}: analytic={ga:.6f} numeric={gn_s} err={err:.4f} [{status}]")
        if not ok:
            all_pass = False

    print(f"  Limit t->0: gamma_eff={ge_0:.6f} ~ gd/2={gd/2:.6f} [{'PASS' if limit_low else 'FAIL'}]")
    print(f"  Limit t->inf: gamma_eff={ge_inf:.6f} ~ gd={gd:.6f} [{'PASS' if limit_high else 'FAIL'}]")
    if not (limit_low and limit_high):
        all_pass = False

    print(f"\nVerdict: {'ALL PASS' if all_pass else 'FAILED'}")
    return all_pass


if __name__ == '__main__':
    success = verify_crossover()
    sys.exit(0 if success else 1)
