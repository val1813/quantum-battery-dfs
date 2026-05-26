# Quantum Battery DFS: Universal Scaling Law for Protectable Quantum Work

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)

Code and data for the paper:

> **Universal Scaling Law for Protectable Quantum Work: Decoherence-Free Energy Storage in Quantum Batteries**  
> Zhongchang Huang (Independent Researcher)

## Central Result

The maximum fraction of quantum work advantage permanently protectable against collective decoherence scales as:

$$R(N) = 1 - c(N)\sqrt{\frac{\ln N}{N}}$$

where $c(N) = \lambda(z^*)/\sqrt{\ln N}$ is determined exactly by the inverse Mills ratio.

DFS-encoded batteries achieve WTP ∝ N; GHZ strategies yield WTP ∝ 1/N — a quadratic separation under collective noise.

## Quick Start

```bash
pip install -r requirements.txt

# Regenerate all CSV data from core physics
python data/generate_all.py

# Reproduce R(N) scaling figure
python figures/fig1_RN_scaling.py

# Run all 13 verification checks (Table III in SM)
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
core/              Core physics modules
  ergotropy.py       Ergotropy and quantum work advantage
  dfs.py             DFS structure, m=0 sector enumeration
  noise.py           Collective/partial dephasing models
  scaling.py         R(N) exact computation and asymptotic formula

data/              All computed CSV data (reproducible via generate_all.py)
  generate_all.py    Master script: regenerates ALL CSV files from core/
  table1_RN_scaling.csv    R(N) for N=2-1000 (Table I)
  table1_extended.csv      Extended R(N) with finer sampling
  thm2_dfs_permanent.csv   DFS singlet DW permanence (Theorem 2)
  thm3_alpha_half.csv      α=0.5 exponent verification (Theorem 3)
  thm5_halflife.csv        Half-life formula verification (Theorem 5)
  thm5_gamma_eff.csv       Crossover rate γ_eff(t) (Theorem 6)
  fig2_wtp_comparison.csv  WTP: DFS vs GHZ (Table II / Fig 2)
  fig4_three_layer.csv     3-qubit three-layer decomposition (Theorem 4)
  partial_collectivity_DW.csv  DW(t) for multiple f values
  disorder_robustness.csv  R(N=4) under frequency disorder

figures/           Scripts reproducing paper figures (~10s each)
  fig1_RN_scaling.py       Fig 1: R(N) vs N
  fig2_wtp_comparison.py   Fig 2: WTP comparison
  fig3_halflife_f.py       Fig 3: τ vs f with platform annotations
  fig4_three_layer_fit.py  Fig 4: Three-layer decomposition
  fig5_robustness.py       Fig 5: Disorder robustness

theorems/          Standalone verification for each theorem (~5s each)
  thm1_permanent_protection.py   Theorem 2: DFS permanence
  thm2_gamma_half_bound.py       Theorem 3: α=0.5 bound
  thm3_three_layer.py            Theorem 4: Three-layer structure
  thm4_halflife_formula.py       Theorem 5: Half-life formula
  thm5_crossover_rate.py         Theorem 6: Crossover rate

verification/      One-shot verification suite
  verify_all.py    Runs all 13 claims from Table III (~30s total)
```

## Data Reproducibility

**All CSV files in `data/` are generated from `core/` functions with no external dependencies.**

To regenerate from scratch:
```bash
python data/generate_all.py
```

This overwrites all CSV files with freshly computed values. The computation is deterministic (fixed random seeds for disorder averaging).

## Reproducing Paper Results

| Claim | Script | Runtime | Expected output |
|-------|--------|---------|-----------------|
| R(N) scaling law (Table I) | `figures/fig1_RN_scaling.py` | ~5s | Error < 1% for N ≥ 50 |
| WTP comparison (Table II) | `figures/fig2_wtp_comparison.py` | ~2s | GHZ ∝ 1/N, DFS ∝ N |
| Half-life formula | `theorems/thm4_halflife_formula.py` | ~20s | Fit error < 2% |
| Three-layer decomposition | `theorems/thm3_three_layer.py` | ~15s | R² > 0.99 |
| All 13 claims | `verification/verify_all.py` | ~30s | All PASS |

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
