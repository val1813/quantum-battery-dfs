# Estimated runtime: ~5 seconds (scans half-life for multiple f values)
"""Run all 13 verification checks from Table III of the paper."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from math import comb, log, sqrt
from core.ergotropy import quantum_work_advantage, ergotropy
from core.noise import collective_dephase, partial_collective_dephase_2qubit, magnetization_values
from core.scaling import R_exact, R_formula


def run_all():
    omega = 0.5
    gamma = 0.01
    H2 = np.array([0.0, 0.5, 0.5, 1.0])
    m2 = np.array([2, 0, 0, -2])

    # Singlet
    rho_s = np.zeros((4, 4), complex)
    rho_s[1, 1] = 0.5; rho_s[2, 2] = 0.5
    rho_s[1, 2] = -0.5; rho_s[2, 1] = -0.5

    PASS = 0; FAIL = 0
    def check(name, condition):
        nonlocal PASS, FAIL
        if condition:
            PASS += 1; print(f"  [PASS] {name}")
        else:
            FAIL += 1; print(f"  [FAIL] {name}")

    print("=" * 60)
    print("TABLE III: Complete Numerical Verification (13 checks)")
    print("=" * 60)

    # 1. DFS singlet permanent
    dw_late = quantum_work_advantage(collective_dephase(rho_s, 1e5, m2, gamma), H2)
    check("1. DFS singlet permanent (t=1e5)", abs(dw_late - 0.25) < 1e-6)

    # 2-4. tau formula
    for idx, f in enumerate([0.99, 0.95, 0.9], start=2):
        ta = np.log(2) / (4 * (1 - f) * gamma)
        tn = next((t for t in range(1, 50000)
                   if quantum_work_advantage(
                       partial_collective_dephase_2qubit(rho_s, t, f, gamma), H2) < 0.125),
                  99999)
        check(f"{idx}. tau(f={f})", abs(ta - tn) / ta < 0.02)

    # 5-7. alpha = 0.5 for N=3,4,5
    for idx, N in enumerate([3, 4, 5]):
        H_N = np.array([0.5 * k for k in range(N)])
        p = np.ones(N) / N; r0 = 1.0 / N
        def dws(s):
            rho = np.diag(p.astype(complex))
            c = r0 * np.sqrt(s)
            for i in range(N):
                for j in range(i + 1, N):
                    rho[i, j] = c; rho[j, i] = c
            return quantum_work_advantage(rho, H_N) if np.linalg.eigvalsh(rho).min() > -1e-8 else 0
        a = (np.log(dws(0.1)) - np.log(dws(0.01))) / (np.log(0.1) - np.log(0.01))
        check(f"{5+idx}. alpha=0.5 N={N} (got {a:.3f})", abs(a - 0.5) < 0.02)

    # 8. gamma_eff formula
    gd = 0.002; delta = 0.1; c0 = 0.2; t = 500
    u = 4 * c0 * np.exp(-gd * t) / delta**2
    ga = gd / 2 * (1 + 1 / np.sqrt(1 + u))
    u2 = 4 * c0 * np.exp(-gd * (t + 0.01)) / delta**2
    w1 = omega * delta / 2 * (np.sqrt(1 + u) - 1)
    w2 = omega * delta / 2 * (np.sqrt(1 + u2) - 1)
    gn = -(np.log(w2) - np.log(w1)) / 0.01
    check("8. gamma_eff formula", abs(ga - gn) / gn < 0.01)

    # 9. R(N) formula for N=100
    r_ex = R_exact(100)
    r_fm = R_formula(100)
    check(f"9. R(100): exact={r_ex:.4f} formula={r_fm:.4f}", abs(r_ex - r_fm) / r_ex < 0.01)

    # 10. R(N) monotone increasing
    check("10. R(1000) > R(100)", R_exact(1000) > R_exact(100))

    # 11. R(1000) > 0.9
    check("11. R(1000) > 0.9", R_exact(1000) > 0.9)

    # 12. Equal superposition optimal
    best = 0; ba = 0
    for a2 in np.linspace(0.01, 0.99, 100):
        rho = np.zeros((4, 4), complex)
        rho[1, 1] = a2; rho[2, 2] = 1 - a2
        rho[1, 2] = np.sqrt(a2 * (1 - a2)); rho[2, 1] = rho[1, 2]
        d = quantum_work_advantage(rho, H2)
        if d > best:
            best = d; ba = a2
    check(f"12. Optimal at 0.5 (got {ba:.2f})", abs(ba - 0.5) < 0.05)

    # 13. GHZ WTP decreases with N
    wtp_2 = 2 * omega / 2 * np.log(2) / (2 * 4 * gamma)
    wtp_10 = 10 * omega / 2 * np.log(2) / (2 * 100 * gamma)
    check("13. GHZ WTP(10) < WTP(2)", wtp_10 < wtp_2)

    print(f"\n{'=' * 60}")
    print(f"RESULT: {PASS} PASS, {FAIL} FAIL out of 13")
    print(f"{'=' * 60}")
    return FAIL == 0


if __name__ == '__main__':
    success = run_all()
    sys.exit(0 if success else 1)
