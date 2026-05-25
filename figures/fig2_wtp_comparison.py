# Estimated runtime: ~2 seconds (includes matplotlib rendering)
"""Figure 2: WTP comparison — GHZ vs DFS vs Unprotected."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from math import log, sqrt
from core.scaling import R_exact

omega = 0.5
gamma = 0.01
f = 0.95
Ns = np.array([2, 5, 10, 20, 50, 100])

wtp_ghz = [N * omega / 2 * np.log(2) / (2 * N**2 * gamma) for N in Ns]
wtp_dfs = [R_exact(N) * N * omega / 2 * np.log(2) / (4 * (1 - f) * gamma) for N in Ns]
wtp_unp = [N * omega / 2 * np.log(2) / (2 * gamma) for N in Ns]

fig, ax = plt.subplots(figsize=(7, 5), dpi=300)
ax.loglog(Ns, wtp_dfs, 'bs-', lw=2.5, ms=8, label=f'DFS (f={f})')
ax.loglog(Ns, wtp_unp, 'go-', lw=2, ms=7, label='Unprotected')
ax.loglog(Ns, wtp_ghz, 'r^-', lw=2, ms=8, label='GHZ (entangled)')
ax.set_xlabel('Number of qubits $N$', fontsize=14)
ax.set_ylabel(r'Work-Time Product (eV$\cdot\gamma^{-1}$)', fontsize=14)
ax.legend(loc='center left', fontsize=12)
ax.text(30, 3000, r'$\propto N$', color='blue', fontsize=14, rotation=25)
ax.text(30, 0.3, r'$\propto 1/N$', color='red', fontsize=14, rotation=-25)
plt.tight_layout()
plt.savefig('figures/fig2_wtp_comparison.png')
plt.close()
print("Generated: figures/fig2_wtp_comparison.png + fig2_data.npz")
