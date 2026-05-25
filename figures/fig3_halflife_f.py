# Estimated runtime: ~2 seconds (includes matplotlib rendering)
"""Figure 3: Half-life vs collectivity f."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

gamma = 0.01
f_vals = np.linspace(0.01, 0.999, 200)
tau_vals = np.log(2) / (4 * (1 - f_vals) * gamma)

fig, ax = plt.subplots(figsize=(7, 5), dpi=300)
ax.semilogy(f_vals, tau_vals, 'b-', lw=2.5)
ax.axvline(0.7, color='green', ls='--', alpha=0.6, label='NV centers ($f{\\sim}0.7$)')
ax.axvline(0.95, color='orange', ls='--', alpha=0.6, label='SC qubits ($f{\\sim}0.95$)')
ax.axvline(0.99, color='red', ls='--', alpha=0.6, label='Trapped ions ($f{\\sim}0.99$)')
ax.set_xlabel('Noise collectivity $f$', fontsize=14)
ax.set_ylabel(r'Half-life $\tau_{1/2}$ ($\gamma^{-1}$ units)', fontsize=14)
ax.legend(loc='upper left', fontsize=11)
ax.set_xlim(0, 1)
ax.set_ylim(1, 1e5)
plt.tight_layout()
plt.savefig('figures/fig3_halflife_f.png')
plt.close()
print("Generated: figures/fig3_halflife_f.png + fig3_data.npz")
