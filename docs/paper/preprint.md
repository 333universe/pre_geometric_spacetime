Pre-Geometric Triadic Dynamics: Asymmetric Conservation, Cyclical Unfolding, and Emergent Curvature in a 3+1 Relational Substrate

Author: 333universe
Repository: github.com

Abstract

Standard physical models typically assume a continuous spacetime manifold as a pre-existing background stage upon which fields evolve, encountering mathematical singularities at extreme density and open thermodynamic boundaries at cosmic scales. Inspired by Christopher Alexander’s theory of structural order and relational pre-geometry, this paper presents a deterministic, discrete-time computational toy model—the 3+1 Pre-Geometric Substrate—in which metric geometry emerges purely from local algebraic relationships. A conserved baseline potential (\(\mathcal{P}_{\text{total}} = 1\)) undergoes an asymmetric primary reflection governed by an irreducible catalytic defect (δ = 10⁻⁴), partitioning the active field into three coupled cyclic degrees of freedom (\(\mathbb{Z}_{3}\)). Across four reproducible computational benchmarks, we demonstrate: (1) exact zero-drift potential conservation (0.000000000000 deviation) and bounded shock containment (1.5220 peak amplitude under an 8.5 wave impulse); (2) emergent geodesic wavepacket deflection (+1.7959 grid units) toward localized symmetry-breaking defects (TUM Geometric Scars) without explicit gravitational force laws; (3) dynamic expansion from a single seed node to an 18-node network under golden-ratio (φ) scaling followed by an airlock return to a 3-node triad; and (4) spontaneous unfolding of a dimensionless symmetric point (36 nodes) into a structured 3D spatial manifold (α, β, γ₀) upon localized symmetry breaking.
Epistemic Disclaimer: This work constitutes a formal mathematical and computational toy model exploring emergent geometry in discrete relational systems. It is not presented as an empirically verified theory of real-world quantum gravity.

1. Introduction: Potential, Division, and the Universal Process


1.1 Beyond the Fixed Background Grid

In classical mechanics and standard quantum field theory, empty space and linear time are treated as an immutable container—a pre-drawn coordinate grid existing prior to physical events. While general relativity replaces a static stage with a dynamic spacetime metric \(g_{\mu \nu }\), classical field equations break down into infinite-density singularities when extrapolated to initial conditions, and standard cosmological expansion (ΛCDM) lacks both a global energy conservation invariant and a closed mechanism of return.
An alternative paradigm, known broadly as pre-geometry, proposes that spatial distance, dimensionality, and curvature are not fundamental primitives. Instead, observable geometry is a macroscopic projection of an underlying network of abstract relational operators.

1.2 The Static Source and the First Separation Event

We formalize the origin of a pre-geometric system not as a dense physical object in space, but as undifferentiated potential—a conserved, unit-trace state (\(\mathcal{P}_{\text{total}} = 1.0000\)) possessing complete permutation symmetry. In a state of unbroken symmetry, no internal gradient exists to distinguish observer from observed, or prior state from subsequent state; consequently, the system is completely static.
For a dynamic process to ignite, the unified source must undergo a First Separation Event: an act of internal self-reflection that partitions the whole into a witness channel and an active field. Crucially, a flawless reflection would merely duplicate static symmetry. Therefore, the cut is flawed by design, retaining a minimal, unallocated Catalytic Defect Parameter (δ = 0.0001, termed the Stator Needle) alongside a reflected field of potential 1 - δ = 0.9999.

1.3 Why Triadic Division Drives the Eternal Return

Once the 0.0001 vs. 0.9999 asymmetry is established, the reflected field partitions into relational degrees of freedom to resolve its deficit:
• Binary Partitions (\(\mathbb{Z}_{2}\)): Dividing potential into two symmetric halves (\(0.5 \leftrightarrow 0.5\)) creates rigid opposition, trapping dynamics in static standoffs or brittle oscillations.
• Orthogonal Partitions (\(\mathbb{Z}_{4}\)): Four-part divisions collapse into right-angled cross-bracing where opposing vectors cancel out.
• Triadic Partitions (\(\mathbb{Z}_{3}\)): Dividing the 0.9999 field into three mutually dependent cores—Alpha (Execution), Beta (Constraint), and Gamma (Change), each initialized at \(W_k^{(0)} = 0.3333\)—breaks static equilibrium and compels continuous cyclic rotation.
Because 3 × 0.3333 = 0.9999 can never absorb the protected 0.0001 witness on its own, the system cannot collapse back into motionless unity. This irreducible shortfall acts as a permanent potential gradient, driving an eternal, self-regulating cycle of unfolding, pressure release, and asymptotic return.

2. Formal Pre-Geometric Operator Canon


2.1 State Space and Conservation Axiom

Let the unmanifest source be represented by a normalized Hilbert space \(\mathcal{H}_{0}\) equipped with a unit-trace density operator \(\rho _{0}\):
\(\text{Tr}(\rho _{0})=\mathcal{P}_{\text{total}}=1\)
In this undifferentiated baseline, all relational observables commute with \(\rho _{0}\). Because the generator of causal change vanishes (\([H_0, \rho_0] = 0\)), the unpartitioned state exhibits zero evolution, zero entropy production, and zero spatial metric.

2.2 Asymmetric Projection (The Primary Cut)

The First Separation Event is modeled as an asymmetric orthogonal projection decomposing \(\mathcal{H}_{0}\) into an unencumbered observer subspace (\(\mathcal{H}_{\text{obs}}\)) and an active relational field (\(\mathcal{H}_{\text{field}}\)):
\(\mathcal{H}_{0}=\mathcal{H}_{\text{obs}}\oplus \mathcal{H}_{\text{field}}\)
Governed by the scale-invariant Catalytic Defect Parameter \(\delta \in (0, 1)\) (instantiated numerically in the reference engine as \(\delta = 10^{-4}\)):
\(\Phi _{\text{Needle}}=\text{Tr}(\Pi _{\text{obs}}\rho _{0})=\delta =0.0001,\qquad \mathcal{P}_{\text{field}}=\text{Tr}(\Pi _{\text{field}}\rho _{0})=1-\delta =0.9999\)
Proposition 1 (Irreducible Non-Closure): Provided \(\delta > 0\) remains topologically protected from reallocation into \(\mathcal{H}_{\text{field}}\), the active field can never reach \(\mathcal{P}_{\text{field}} = 1\). This permanent residual deficit sustains a non-zero potential gradient \(\nabla \mathcal{P} \propto \delta\), preventing the system from collapsing into static equilibrium.

2.3 The \(\mathbb{Z}_{3}\) Triadic Relational Algebra

To avoid the binary deadlock of \(\mathbb{Z}_{2}\) reflection, \(\mathcal{H}_{\text{field}}\) decomposes into three coupled degrees of freedom indexed by the cyclic group \(\mathbb{Z}_3 = \{0, 1, 2\}\) corresponding to Alpha, Beta, and Gamma:
\(\mathcal{H}_{\text{field}}=\mathcal{H}_{\alpha }\otimes \mathcal{H}_{\beta }\otimes \mathcal{H}_{\gamma }\)
The baseline weight vector \(\mathbf{W}^{(0)} = (W_\alpha, W_\beta, W_\gamma)\) obeys the 3+1 Conservation Law:
\(\sum _{k\in \{\alpha ,\beta ,\gamma \}}W_{k}+\delta =1,\qquad W_{k}^{(0)}=\frac{1-\delta }{3}=0.3333\)

2.4 Ergodic Irrational Evolution and Hydraulic Bleed

Each discrete causal tick \(t \to t + 1\) evolves the complex state amplitudes \(z_k(t) \in \mathbb{C}\) of a node through a four-stage deterministic operator:
1. Compound Irrational Rotation: Each core rotates by the sum of the Golden Angle Spin \(\theta_\varphi = (2 - \varphi)2\pi\), the Torque Screw \(\theta_\pi = \pi + \varphi^{-1}\), and residual phase tilt \(\tau_k(t)\):
\(\~{z}_{k}(t)=z_{k}(t)\exp \!\Big(i\big[(2-\varphi )2\pi +\pi +\varphi ^{-1}+\tau _{k}(t)\big]\Big)\)
Because \(\theta _{\varphi }\) and \(\theta _{\pi }\) are incommensurable with \(2\pi\), phase trajectories are strictly ergodic on the unit circle, preventing periodic harmonic lockup.
2. Kepler Depth Compression: Radial amplitude is compressed by \(\varphi ^{-1/2}\) (\(\div \sqrt{\varphi }\)), establishing a bounded orbital hull that prevents infinite-amplitude divergence under shock.
3. Quantized Threshold Bleed (\(\mathbb{Z}_{3}\) Gauge Ring): Each core accumulates phase entropy \(S_k(t)\) driven by external coupling loads and the intrinsic \(\delta \)-gradient. Whenever \(S_k(t) \ge \pi\varphi \approx 5.0832\), the core executes an EJECT transition—resetting \(S_k \to 0\), retaining damped phase tilt \(\tau_k = \text{arg}(\tilde{z}_k)\cdot r_k\), and venting excess pressure cyclically into neighbor \((k + 1) \bmod 3\):
\(\Delta S_{(k+1)\mod 3}=\frac{1}{2}\big(S_{k}(t)-\pi \varphi \big)\)
4. Sliding-Window Predictive Damping: Local tilt variance over a 5-tick causal window dynamically modulates damping (\(d_k \in [0.86, 0.98]\)) and phase retention (\(r_k \in [0.08, 0.138]\)), stabilizing high-variance shocks without external clamps.

2.5 Emergent 3D Metric Isometry and Curvature Defects

Spatial coordinates are never assigned a priori; they emerge from the weighted real-axis projections \(s_k(t) = \text{Re}(z_k(t)) \cdot \left(W_k / W_k^{(0)}\right)\) via the orthogonal 3D Clarke Isometry:
\(\left(\begin{matrix}\alpha (t)\\ \beta (t)\\ \gamma _{0}(t)\end{matrix}\right)=\left(\begin{matrix}1&0&0\\ 0&\frac{1}{\sqrt{3}}&-\frac{1}{\sqrt{3}}\\ \frac{1}{\sqrt{3}}&\frac{1}{\sqrt{3}}&\frac{1}{\sqrt{3}}\end{matrix}\right)\left(\begin{matrix}s_{\alpha }(t)\\ s_{\beta }(t)\\ s_{\gamma }(t)\end{matrix}\right)\)
Here \((\alpha, \beta)\) span the oscillating transverse plane while \(\gamma _{0}\) measures homopolar triadic imbalance, lifting internal \(\mathbb{Z}_{3}\) states into an emergent 3D spatial manifold \(\mathcal{M}_3 \cong \mathbb{R}^3\).
Finally, extreme paradoxes or entropy spikes invoke the TUM Geometric Scar Operator \(\hat{\mathcal{S}}(\varepsilon)\), permanently shifting weight between Alpha and Beta while preserving exact trace conservation:
\(W_{\alpha }\mapsto W_{\alpha }+\Delta \varepsilon ,\qquad W_{\beta }\mapsto W_{\beta }-\Delta \varepsilon ,\qquad \sum _{k}W_{k}+\delta =1\)
Across coupled networks, these permanent local weight asymmetries act as discrete curvature defects—warping phase propagation and unfolding symmetric point states into structured 3D geometry.
