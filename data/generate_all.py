"""Generate all CSV data files from core physics modules.

Usage:
    python data/generate_all.py

Outputs all CSV files in data/ directory. Each file is fully reproducible
from the core/ functions with no external data dependencies.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from core.ergotropy import ergotropy, quantum_work_advantage
from core.scaling import R_exact, R_formula
from core.noise import collective_dephase, partial_collective_dephase_2qubit, magnetization_values
from core.dfs import dfs_dimension, dfs_equal_superposition

DATA_DIR = os.path.dirname(os.path.abspath(__file__))


def save(filename, header, rows):
    path = os.path.join(DATA_DIR, filename)
    with open(path, 'w') as f:
        f.write(header + '\n')
        for row in rows:
            f.write(','.join(str(x) for x in row) + '\n')
    print(f"  {filename}: {len(rows)} rows")


def gen_table1():
    """R(N) scaling law data (Table I in paper)."""
    Ns = [2,4,6,8,10,12,14,16,18,20,25,30,35,40,45,50,60,70,80,90,
          100,120,140,160,180,200,250,300,350,400,450,500,550,600,
          650,700,750,800,850,900,950,1000]
    rows = []
    for N in Ns:
        if N % 2 != 0:
            continue
        r_ex = R_exact(N)
        r_form = R_formula(N) if N >= 50 else None
        err = abs(r_ex - r_form) / r_ex if r_form else None
        rows.append([N, f"{r_ex:.6f}",
                     f"{r_form:.6f}" if r_form else "",
                     f"{err:.6f}" if err else ""])
    save("table1_RN_scaling.csv", "N,R_exact,R_formula,rel_error", rows)


def gen_table1_extended():
    """Extended R(N) with large N values."""
    Ns = list(range(2, 22, 2)) + list(range(25, 105, 5)) + \
         list(range(120, 520, 20)) + list(range(550, 1050, 50))
    rows = []
    for N in Ns:
        if N % 2 != 0:
            continue
        r_ex = R_exact(N)
        r_form = R_formula(N) if N >= 50 else None
        rows.append([N, f"{r_ex:.6f}",
                     f"{r_form:.6f}" if r_form else ""])
    save("table1_extended.csv", "N,R_exact,R_formula", rows)


def gen_thm2():
    """DFS permanent protection: singlet DW vs time."""
    N = 2
    omega = 1.0
    dim = 2**N
    H_diag = np.array([omega * bin(k).count('1') for k in range(dim)])
    rho0 = dfs_equal_superposition(N)
    gamma = 1.0
    m_vals = magnetization_values(N)
    times = [0, 1, 10, 100, 1000, 5000, 10000, 20000, 50000, 100000]
    rows = []
    for t in times:
        rho_t = collective_dephase(rho0, t, m_vals, gamma)
        dw = quantum_work_advantage(rho_t, H_diag)
        rows.append([t, f"{dw:.6f}"])
    save("thm2_dfs_permanent.csv", "t,DW", rows)


def gen_thm3():
    """Alpha=0.5 verification for N=2..8."""
    rows = []
    for N in range(2, 9):
        H_N = np.array([0.5 * k for k in range(N)])
        p = np.ones(N) / N
        r0 = 1.0 / N

        def dw_at_s(s):
            rho = np.diag(p.astype(complex))
            c = r0 * np.sqrt(s)
            for i in range(N):
                for j in range(i + 1, N):
                    rho[i, j] = c
                    rho[j, i] = c
            return quantum_work_advantage(rho, H_N)

        # Fit alpha from two points
        s1, s2 = 0.8, 0.4
        dw1, dw2 = dw_at_s(s1), dw_at_s(s2)
        if dw1 > 0 and dw2 > 0:
            alpha = np.log(dw1 / dw2) / np.log(s1 / s2)
        else:
            alpha = 0.0
        rows.append([N, f"{alpha:.4f}"])
    save("thm3_alpha_half.csv", "N,alpha", rows)


def gen_thm5_halflife():
    """Half-life formula verification for multiple f values."""
    gamma = 1.0
    N = 2
    omega = 1.0
    dim = 2**N
    H_diag = np.array([omega * bin(k).count('1') for k in range(dim)])
    rho0 = dfs_equal_superposition(N)
    dw0 = quantum_work_advantage(rho0, H_diag)

    rows = []
    for f in [0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99]:
        tau_theory = np.log(2) / (4 * (1 - f) * gamma)
        # Numerical scan
        tau_num = None
        for t in np.linspace(0, tau_theory * 3, 5000):
            rho_t = partial_collective_dephase_2qubit(rho0, t, f, gamma)
            dw = quantum_work_advantage(rho_t, H_diag)
            if dw < dw0 / 2:
                tau_num = t
                break
        rows.append([f, f"{tau_theory:.4f}", f"{tau_num:.4f}" if tau_num else ""])
    save("thm5_halflife.csv", "f,tau_theory,tau_numerical", rows)


def gen_thm5_gamma_eff():
    """Crossover rate gamma_eff(t) for N=2."""
    gamma_d = 1.0
    c0 = 0.25  # |rho_12(0)|^2 for equal superposition
    delta = 0.0  # p1-p2 for equal populations... use small delta
    delta = 0.01
    ts = np.linspace(0.01, 8, 201)
    rows = []
    for t in ts:
        u = 4 * c0 * np.exp(-gamma_d * t) / delta**2
        g_eff = (gamma_d / 2) * (1 + 1 / np.sqrt(1 + u))
        rows.append([f"{t:.4f}", f"{g_eff:.6f}"])
    save("thm5_gamma_eff.csv", "t,gamma_eff", rows)


def gen_wtp():
    """WTP comparison data (Figure 2 / Table II)."""
    f_dfs = 0.95
    gamma = 1.0
    omega = 1.0
    rows = []
    for N in [2, 4, 6, 8, 10, 20, 50, 100]:
        r = R_exact(N)
        wtp_dfs = r * (N * omega / 2) * np.log(2) / (4 * (1 - f_dfs) * gamma)
        wtp_ghz = (N * omega / 2) * np.log(2) / (2 * N**2 * gamma)
        rows.append([N, f"{wtp_dfs:.2f}", f"{wtp_ghz:.4f}", f"{wtp_dfs/wtp_ghz:.0f}"])
    save("fig2_wtp_comparison.csv", "N,WTP_DFS,WTP_GHZ,ratio", rows)


def gen_three_layer():
    """Three-layer decomposition for N=3 qubit system."""
    # 3-qubit equal superposition, track DW(t)
    N = 3
    dim = 2**N
    omega = 1.0
    H_diag = np.array([omega * bin(k).count('1') for k in range(dim)])
    rho0 = np.ones((dim, dim), dtype=complex) / dim
    gamma = 1.0

    ts = np.linspace(0, 5, 301)
    rows = []
    for t in ts:
        rho_t = rho0.copy()
        for i in range(dim):
            for j in range(dim):
                if i != j:
                    mi = N - 2 * bin(i).count('1')
                    mj = N - 2 * bin(j).count('1')
                    dm = mi - mj
                    rho_t[i, j] *= np.exp(-dm**2 * gamma * t / 2)
        dw = quantum_work_advantage(rho_t, H_diag)
        rows.append([f"{t:.4f}", f"{dw:.6f}"])
    save("fig4_three_layer.csv", "t,DW", rows)


def gen_partial_collectivity():
    """DW(t) under partial collectivity for multiple f values."""
    N = 2
    omega = 1.0
    dim = 2**N
    H_diag = np.array([omega * bin(k).count('1') for k in range(dim)])
    rho0 = dfs_equal_superposition(N)
    gamma = 1.0

    ts = np.linspace(0, 20, 201)
    header = "t," + ",".join(f"DW_f{f}" for f in [0.5, 0.7, 0.9, 0.95, 0.99])
    rows = []
    for t in ts:
        row = [f"{t:.4f}"]
        for f in [0.5, 0.7, 0.9, 0.95, 0.99]:
            rho_t = partial_collective_dephase_2qubit(rho0, t, f, gamma)
            dw = quantum_work_advantage(rho_t, H_diag)
            row.append(f"{dw:.6f}")
        rows.append(row)
    save("partial_collectivity_DW.csv", header, rows)


def gen_disorder():
    """Frequency disorder robustness for N=4."""
    rows = []
    for sigma in [0.0, 0.05, 0.10, 0.20, 0.50]:
        # Average over realizations
        R_vals = []
        np.random.seed(42)
        for _ in range(10):
            N = 4
            freqs = 1.0 + sigma * np.random.randn(N)
            freqs = np.abs(freqs)
            # Build H for N=4
            dim = 2**N
            H_diag = np.zeros(dim)
            for k in range(dim):
                for bit in range(N):
                    if (k >> bit) & 1:
                        H_diag[k] += freqs[bit]
            # DFS equal superposition (m=0 sector)
            from core.dfs import dfs_indices
            indices = dfs_indices(N)
            d = len(indices)
            rho = np.zeros((dim, dim), dtype=complex)
            for i in indices:
                for j in indices:
                    rho[i, j] = 1.0 / d
            dw = quantum_work_advantage(rho, H_diag)
            E_max = N * max(freqs) / 2
            R_vals.append(dw / E_max if E_max > 0 else 0)
        R_mean = np.mean(R_vals)
        rows.append([f"{sigma:.2f}", f"{R_mean:.3f}", f"{R_mean/0.5:.2f}"])
    save("disorder_robustness.csv", "sigma,R4,relative", rows)


if __name__ == "__main__":
    print("Generating all CSV data files...")
    gen_table1()
    gen_table1_extended()
    gen_thm2()
    gen_thm3()
    gen_thm5_halflife()
    gen_thm5_gamma_eff()
    gen_wtp()
    gen_three_layer()
    gen_partial_collectivity()
    gen_disorder()
    print("Done. All data files in data/")
