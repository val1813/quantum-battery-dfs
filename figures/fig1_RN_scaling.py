# Estimated runtime: ~2 seconds (includes matplotlib rendering)
"""Figure 1: R(N) scaling law — central result of the paper."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from core.scaling import R_exact, R_formula

Ns = list(range(2, 201))
R_num = [R_exact(N) for N in Ns]
R_fm = [R_formula(N) for N in Ns]

fig, ax = plt.subplots(figsize=(7, 5), dpi=300)
ax.plot(Ns, R_num, 'b-', lw=2, label='Exact')
ax.plot(Ns, R_fm, 'r--', lw=1.5, label=r'$1 - 0.88\sqrt{\ln N / N}$')
ax.axhline(1.0, color='gray', ls=':', alpha=0.5)
ax.set_xlabel('Number of qubits $N$', fontsize=14)
ax.set_ylabel('Protection ratio $R(N)$', fontsize=14)
ax.legend(loc='lower right', fontsize=12)
ax.set_ylim(0.4, 1.05)
ax.set_xlim(2, 200)
plt.tight_layout()
plt.savefig('figures/fig1_RN_scaling.png')
plt.close()
print("Generated: figures/fig1_RN_scaling.png + fig1_data.npz")
