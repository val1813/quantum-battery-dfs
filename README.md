# Quantum Battery DFS: Universal Scaling Law for Protectable Quantum Work

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)

Code and data for the paper:

> **Universal Scaling Law for Protectable Quantum Work: Decoherence-Free Energy Storage in Quantum Batteries**  
> Huang Zhongchang (Independent Researcher)

## Central Result

The maximum fraction of quantum work advantage permanently protectable against collective decoherence scales as:

$$R(N) = 1 - 0.88\sqrt{\frac{\ln N}{N}}$$

DFS-encoded batteries achieve WTP ∝ N; GHZ strategies yield WTP ∝ 1/N — a quadratic reversal under collective noise.

## Quick Start

```bash
pip install -r requirements.txt

# Reproduce R(N) scaling (Table I in paper)
python figures/fig1_RN_scaling.py

# Run all 13 verification checks (Table III)
# Note: takes ~30 seconds due to half-life scanning
python verification/verify_all.py
```

## Requirements

```
numpy>=1.24
scipy>=1.10
matplotlib>=3.7
```

## Repository Structure

```
core/          Core physics: ergotropy, DFS, noise models, R(N) computation
data/          All computed CSV data (reproducible via scripts)
theorems/      Standalone verification script for each theorem (~5s each)
figures/       Scripts reproducing all paper figures (~10s each)
verification/  One-shot verification of all 13 claims (~30s total)
paper/         Paper manuscript
```

## Reproducing Paper Results

| Claim | Script | Runtime | Expected output |
|-------|--------|---------|-----------------|
| R(N) scaling law (Table I) | `figures/fig1_RN_scaling.py` | ~5s | Error < 1% for N ≥ 50 |
| WTP comparison (Fig. 2) | `figures/fig2_wtp_comparison.py` | ~2s | GHZ ∝ 1/N, DFS ∝ N |
| Half-life formula | `theorems/thm4_halflife_formula.py` | ~20s | Fit error < 2% |
| Three-layer decomposition | `theorems/thm3_three_layer.py` | ~15s | R² > 0.99 |
| All 13 claims | `verification/verify_all.py` | ~30s | All PASS |

## Key Physics

**Why GHZ fails for storage:** A GHZ state of N qubits decoheres at rate 2N²γ under collective dephasing, so WTP = (Nω/2) · (ln2/2N²γ) ∝ 1/N — worse with every added qubit.

**Why DFS works:** States within the m=0 magnetization sector have Δm=0 for all pairs, experiencing zero collective dephasing. The fraction R(N) of quantum work encodable in this sector approaches 1 sub-algebraically.

**Engineering implication:** The design target shifts from reducing γ (hard) to increasing noise collectivity f (achievable via correlated environments in trapped ions and superconducting qubits).

## Citation

```bibtex
@article{huang2026quantum,
  title={Universal Scaling Law for Protectable Quantum Work: 
         Decoherence-Free Energy Storage in Quantum Batteries},
  author={Huang, Zhongchang},
  year={2026}
}
```

## License

MIT. See [LICENSE](LICENSE).
