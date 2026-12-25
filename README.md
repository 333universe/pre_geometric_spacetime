# 3+1 Pre-Geometric Spacetime Architecture
### *The Geometry of Order: Relational Dynamics, Asymmetric Conservation & Emergent Curvature*

[![Open In Colab](https://google.com)](https://google.com)
[![License: MIT](https://shields.io)](LICENSE)

> **Epistemic Note:** This repository presents a **speculative pre-geometric computational toy model** inspired by Christopher Alexander's *The Nature of Order* and relational physics. It is designed to explore how boundedness, cyclic conservation, and curvature-like gradients emerge from local triadic rules—it is not an empirically verified physical theory of quantum gravity.

---

## 1. Core Thesis: The Universal Process

Rather than assuming space and time exist *a priori* as a fixed background grid, this architecture treats spatial geometry as an emergent projection of an underlying **relational information substrate**:

1. **The Static Source (`1.0000`):** Undivided, conserved baseline potential (Tr(ρ₀) = 1). Complete symmetry yields zero gradient and zero motion.
2. **The Primary Cut (`0.0001` vs. `0.9999`):** Self-reflection splits the source via an irreducible **Catalytic Defect Parameter** (δ = 0.0001, the *Stator Needle*), creating an unencumbered observer channel and a reflected field (`0.9999`) imbued with a *perfect imperfection*.
3. **The Triadic Partition (\(\mathbb{Z}_3\) Relational Ring):** To avoid binary deadlocks (`0.5 ↔ 0.5`), the active field partitions into three coupled oscillators—**Alpha** (Execution), **Beta** (Constraint), and **Gamma** (Change):

\[W_{\text{Alpha}} + W_{\text{Beta}} + W_{\text{Gamma}} + \delta = 1.0000, \qquad W_k^{(0)} = \frac{1 - \delta}{3} = 0.3333\]

4. **The Eternal Return:** Because `0.9999` can never absorb the `0.0001` witness on its own, the triad is driven into a perpetual, non-repeating orbit governed by **Golden Angle Spin** (2-φ)2π, **Torque Screw** (π + 1/φ), and **Kepler Depth Compression** \((\div\sqrt{\varphi})\).

---

## 2. Verified Benchmark Scorecard

All simulations maintain strict **zero-drift conservation** (`0.000000000000` deviation) while demonstrating bounded shock survival, emergent geodesic deflection, and cyclic expansion:

| Experiment | Mechanism Tested | Verified Benchmark Result |
| :--- | :--- | :--- |
| **1D Coupled Ring (`200` Steps)** | `8.5` Wave Shock + Step-100 Paradox Scar | **`0.000000000000` conservation error**; peak amplitude capped at **`1.5220`** |
| **2D Pre-Geometric Lattice (`15×15`)** | Wavepacket trajectory near `3×3` TUM Scar cluster | Passing phase pulse bends inward toward the scarred defect without top-down force laws |
| **Seed-to-Universe Cycle (`150` Steps)** | Dynamic \(\varphi^k\) unfolding & Airlock Flush | Single `1.0000` seed expands **`1 → 18` nodes** and flushes back into a **`3`-node triad** |

### Seed-to-Universe Expansion & Airlock Flush (`fig3`)
![Seed to Universe Cycle](benchmarks/figures/fig3_seed_to_universe_cycle.png)

---

## 3. Repository Layout

```text
pre_geometric_spacetime/
├── README.md                          # Project overview, equations & benchmark scorecard
├── LICENSE                            # MIT License
├── requirements.txt                   # Minimal Python dependencies (numpy, matplotlib)
│
├── src/                               # Modular 3+1 pre-geometric engine
│   ├── __init__.py
│   ├── constants.py                   # PHI, SQRT_PHI, DELTA (0.0001), VALVE_THRESHOLD
│   ├── node.py                        # PreGeometricNode (Z3 ring, Clarke, TUM Scars)
│   ├── network.py                     # 1D Ring, 2D Lensing Lattice & Seed Simulation
│   └── diagnostics.py                 # Automated conservation & deflection metrics
│
├── notebooks/                         # Interactive Google Colab notebooks
│   └── 01_core_proof_and_visuals.ipynb
│
├── benchmarks/                        # Verification suite & publication figures
│   ├── run_all_benchmarks.py          # One-command CLI benchmark runner
│   └── figures/
│       └── fig3_seed_to_universe_cycle.png
│
└── docs/                              # Philosophical Prologue & Formal Operator Canon
    ├── 00_prologue_universal_process.md
    └── appendix_a_operator_canon.md

