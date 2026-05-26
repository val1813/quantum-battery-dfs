# Estimated runtime: ~3 seconds
"""Figure 5: Robustness of DFS protection to frequency disorder and preparation errors."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from core.ergotropy import quantum_work_advantage
from core.noise import collective_dephase, magnetization_values

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5), dpi=300)

# Panel (a): Frequency disorder
omega = 0.5
N = 4
np.random.seed(42)
disorders = np.linspace(0, 0.5, 20)
R_mean = []
R_std = []

for sigma in disorders:
    Rs = []
    for trial in range(10):
        omegas = omega * (1 + sigma * np.random.randn(N))
        omegas = np.abs(omegas)
        dim = 2**N
        H_diag = np.array([sum(omegas[i] for i in range(N) if (k >> i) & 1) for k in range(dim)])
        m_vals = magnetization_values(N)
        dfs_idx = [k for k in range(dim) if m_vals[k] == 0]
        d = len(dfs_idx)
        rho = np.zeros((dim, dim), complex)
        for i in dfs_idx:
            for j in dfs_idx:
                rho[i, j] = 1.0 / d
        rho_inf = collective_dephase(rho, 1e6, m_vals, 0.01)
        dw_inf = quantum_work_advantage(rho_inf, H_diag)
        rho_all = np.ones((dim, dim), complex) / dim
        dw_max = quantum_work_advantage(rho_all, H_diag)
        Rs.append(dw_inf / dw_max if dw_max > 0 else 0)
    R_mean.append(np.mean(Rs))
    R_std.append(np.std(Rs))

ax1.errorbar(disorders * 100, R_mean, yerr=R_std, fmt='bo-', lw=2, ms=5, capsize=3)
ax1.axhline(0.5, color='gray', ls=':', alpha=0.5, label='Clean $R(4)=0.50$')
ax1.set_xlabel('Frequency disorder $\\sigma/\\omega$ (%)', fontsize=13)
ax1.set_ylabel('$R(N=4)$', fontsize=13)
ax1.set_title('(a) Robustness to frequency disorder', fontsize=13)
ax1.legend(fontsize=11)
ax1.set_ylim(0, 0.65)

# Panel (b): Preparation imperfection
epsilons = np.linspace(0, 0.3, 15)
dw_initial = []
dw_retained = []
H_diag = np.array([0.5 * bin(k).count('1') for k in range(16)])
m_vals = magnetization_values(4)
dfs_idx = [k for k in range(16) if m_vals[k] == 0]
d = len(dfs_idx)
rho_dfs = np.zeros((16, 16), complex)
for i in dfs_idx:
    for j in dfs_idx:
        rho_dfs[i, j] = 1.0 / d

for eps in epsilons:
    rho_noise = np.eye(16, dtype=complex) / 16
    rho_imp = (1 - eps) * rho_dfs + eps * rho_noise
    dw0 = quantum_work_advantage(rho_imp, H_diag)
    rho_late = collective_dephase(rho_imp, 1e5, m_vals, 0.01)
    dw_late = quantum_work_advantage(rho_late, H_diag)
    dw_initial.append(dw0)
    dw_retained.append(dw_late / dw0 if dw0 > 1e-10 else 0)

ax2.plot(epsilons * 100, [d * 100 for d in dw_retained], 'rs-', lw=2, ms=6, label='Retained fraction')
ax2.axhline(100, color='gray', ls=':', alpha=0.5)
ax2.set_xlabel('Preparation error $\\epsilon$ (%)', fontsize=13)
ax2.set_ylabel('DW retained after dephasing (%)', fontsize=13)
ax2.set_title('(b) Robustness to preparation error', fontsize=13)
ax2.legend(fontsize=11)
ax2.set_ylim(95, 101)

plt.tight_layout()
plt.savefig('figures/fig5_robustness.png')
plt.close()
print("Generated: figures/fig5_robustness.png")
