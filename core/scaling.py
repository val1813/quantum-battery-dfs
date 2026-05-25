"""R(N) scaling law: exact computation and asymptotic formula."""
import numpy as np
from math import comb, log, sqrt


def R_exact(N: int, omega: float = 0.5) -> float:
    """Compute exact R(N) = DW_DFS / DW_total.

    DW_DFS = (1/d) * sum of d lowest energies in the 2^N spectrum,
    where d = C(N, N//2) is the DFS dimension.
    DW_total = N * omega / 2 (maximum quantum work advantage).
    """
    d = comb(N, N // 2)
    filled = 0
    energy_sum = 0.0
    for k in range(N + 1):
        degeneracy = comb(N, k)
        take = min(degeneracy, d - filled)
        energy_sum += take * k * omega
        filled += take
        if filled >= d:
            break
    DW_DFS = energy_sum / d
    DW_total = N * omega / 2
    return DW_DFS / DW_total


def R_formula(N: int) -> float:
    """Asymptotic formula: R(N) = 1 - 0.88 * sqrt(ln(N)/N)."""
    if N < 2:
        return 0.0
    return 1.0 - 0.88 * sqrt(log(N) / N)


def compute_R_table(Ns: list = None, omega: float = 0.5) -> list:
    """Compute Table I: R(N) exact vs formula for a list of N values."""
    if Ns is None:
        Ns = [4, 10, 50, 100, 200, 500, 1000]
    results = []
    for N in Ns:
        r_ex = R_exact(N, omega)
        r_fm = R_formula(N) if N >= 50 else None
        err = abs(r_ex - r_fm) / r_ex if r_fm is not None else None
        results.append({
            'N': N,
            'R_exact': r_ex,
            'R_formula': r_fm,
            'relative_error': err
        })
    return results


if __name__ == '__main__':
    print("Table I: R(N) Scaling Law Verification")
    print(f"{'N':>6} {'R(exact)':>10} {'R(formula)':>11} {'Error':>8}")
    print("-" * 40)
    for row in compute_R_table():
        fm = f"{row['R_formula']:.4f}" if row['R_formula'] else "—"
        er = f"{row['relative_error']:.1%}" if row['relative_error'] else "—"
        print(f"{row['N']:>6} {row['R_exact']:>10.4f} {fm:>11} {er:>8}")
