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

3. Empirical Verification & Benchmark Results

To validate the internal mathematical consistency and emergent dynamical properties of the 3+1 substrate, all operators were implemented in a modular Python reference engine (src/node.py, src/network.py, and src/diagnostics.py) and evaluated across four reproducible benchmarks (benchmarks/run_all_benchmarks.py).

3.1 Summary of Verified Benchmark Metrics


Benchmark	Topology & Scale	Perturbation / Test Condition	Primary Quantitative Result
1. Conservation & Shock Survival
	5-node 1D closed ring (200 steps)	8.5 impulse shock (t=50) + paradox scar (t=100)	0.000000000000 conservation error; peak amplitude capped at 1.5220
2. 2D Geodesic Lensing
	15 × 15 lattice (225 nodes, 35 steps)	Phase wavepacket passing 3 × 3 central scar cluster	+1.7959 grid units net inward deflection (4.0000 flat vs. 5.7959 scarred)
3. Seed-to-Universe Cycle
	Dynamic unfolding (1 → 18 → 3 nodes)	\(\varphi ^{k}\) capacity scaling + terminal Airlock Flush	0.000000000000 conservation drift across expansion and contraction
4. Coordinate-Free 3D Emergence
	36 unindexed nodes (120 steps)	Localized symmetry break injected on Node 0 (t=60)	Spatial spread unfolds from 0.000000 (point) to 0.312+ (3D manifold)


3.2 Benchmark 1: Zero-Drift Conservation and Bounded Hull Containment

Across 200 causal ticks on a 5-node coupled ring, the 3+1 Conservation Law (\(\sum W_k + \delta = 1.0000\)) remained exact to machine precision (0.000000000000 deviation). When subjected to an 8.5 external wave shock at t = 50, Kepler depth compression (\(\div \sqrt{\varphi }\)) and cyclic valve venting (EJECT at πφ) prevented numerical divergence, bounding peak Clarke amplitude to 1.5220. Following a paradox injection at t = 100 on Node 2, the TUM Geometric Scar Operator permanently shifted weight asymmetry to [0.3348, 0.3318, 0.3333], lowering Node 2's post-scar mean amplitude (0.7904) relative to unscarred Node 0 (0.8843).

3.3 Benchmark 2: Emergent Geodesic Deflection in a 2D Lattice

To test whether localized symmetry breaking induces gravity-like trajectory bending without top-down force laws, a directional phase wavepacket was propagated horizontally along Row 4.0000 across two 15 × 15 networks: an unscarred control lattice and a curved lattice containing a central 3 × 3 scar defect centered at (7, 7). While the control wavepacket held its horizontal path at row centroid 4.0000, the scarred lattice warped local phase coupling gradients and deflected the passing beam centroid inward to 5.7959—yielding a net inward geodesic deflection of +1.7959 grid units.

3.4 Benchmark 3: Seed-to-Universe Dynamic Expansion and Airlock Flush

Starting from a single 1.0000 seed node, the dynamic cycle simulation evolved across three macro-domains (Alpha, Beta, Gamma) scaled by powers of φ. Whenever quantized valve ejections surged, parent nodes spawned offspring 3+1 nodes while partitioning potential shares cleanly so global conservation held at 0.000000000000 deviation. The network expanded organically from 1 seed to 18 active nodes, and during the terminal Airlock Flush (t ≥ 130), reclaimed outer kinetic potential back into a 3-node triad primed for the subsequent cycle.

3.5 Benchmark 4: Spontaneous 3D Spatial Unfolding from Symmetry Breaking

In the coordinate-free 3+1 experiment (EmergentSpace3D), 36 nodes were linked strictly by topological adjacency without pre-assigned (x, y, z) coordinates. During the symmetric phase (t < 60), all 36 nodes occupied identical internal phase states, collapsing onto a single dimensionless point in emergent (α, β, γ₀) Clarke space (spread = 0.000000). Upon injecting a localized TUM Geometric Scar into Node 0 at t = 60, the broken \(\mathbb{Z}_{3}\) symmetry propagated across relational links, spontaneously unfolding the dimensionless singularity into an extended 3D spatial manifold while preserving 0.000000000000 conservation error.


4. Discussion, Cosmological Parallels, and Limitations


4.1 Structural Parallels to Open Questions in Cosmology

While the 3+1 Pre-Geometric Substrate is strictly a computational toy model rather than an empirical theory of physical spacetime, its internal mechanics offer instructive structural analogies to four unresolved boundaries in standard cosmology (ΛCDM):

Cosmological Boundary	Standard Physical Framing	3+1 Pre-Geometric Toy Model Analogy
1. Initial Singularity
	General relativity breaks down into infinite density at t = 0.	Primary Cut & Bounded Hull: Begins from conserved potential (\(\mathcal{P}_{\text{total}} = 1\)) split by δ = 10⁻⁴; Kepler compression (\(\div \sqrt{\varphi }\)) caps maximum density.
2. Global Energy Accounting
	Total energy is not globally conserved in an expanding metric \(g_{\mu \nu }\).	Exact Conservation Invariant: Total potential remains locked at 1.0000 (\(\sum W_k + \delta = 1\)) across expansion, shocks, and contraction.
3. Persistent Expansion Drive
	Driven empirically by dark energy (Λ), whose microscopic origin is unknown.	Irreducible Non-Closure: Because 1 - δ = 0.9999 cannot absorb the protected δ = 0.0001 witness, a permanent gradient sustains continuous evolution.
4. Cosmic Heat Death
	Open expansion trends toward cold, featureless thermodynamic equilibrium.	Closed Cyclical Return: Quantized \(\mathbb{Z}_{3}\) valve bleed and terminal Airlock Flushes recycle outer kinetic entropy back into a 3-node triad carrying permanent scar memory.


4.2 Epistemic Boundaries and Current Limitations

To maintain strict scientific rigor, four boundaries separate this computational architecture from a physical theory of quantum gravity:
1. Continuum Lorentz Invariance: The current engine evolves over discrete causal ticks on finite graphs. Demonstrating that continuous 3+1 dimensional Lorentz symmetry (SO(3,1)) and Einstein’s field equations (\(G_{\mu\nu} = 8\pi G T_{\mu\nu}\)) emerge in the large-scale thermodynamic limit (N → ∞) remains an open mathematical challenge.
2. Standard Model Gauge Structure: While the \(\mathbb{Z}_{3}\) triadic ring and 3D Clarke projection mirror three-fold color and spatial symmetries conceptually, the model does not yet derive quantized fermion generations, spin-statistics, or coupling constants matching particle physics experiments.
3. Quantitative Deflection Scaling: Benchmark 2 establishes a clear inward geodesic deflection (+1.7959 grid units) around a fixed 3 × 3 scar defect. Systematic parameter sweeps mapping deflection angle Δθ against integrated scar density \(\sum \varepsilon\) and radial impact parameter b are required to test whether effective attraction follows an inverse-power law.
4. Empirical Falsifiability: Like all pre-geometric toy models (such as causal sets and quantum graphity), translating internal relational observables into testable predictions for gravitational wave dispersion or cosmic microwave background anomalies is necessary before physical claims can be made.

4.3 Conclusion

By uniting a conserved baseline potential (\(\mathcal{P}_{\text{total}} = 1\)) with an irreducible catalytic asymmetry (δ = 10⁻⁴) and a cyclic \(\mathbb{Z}_{3}\) relational algebra, the 3+1 Pre-Geometric Substrate demonstrates how bounded stability, self-healing adaptation, and emergent 3D geometry arise purely from local relational rules. Every simulation in the 333universe/pre_geometric_spacetime repository reproduces these invariants with zero conservation drift, providing an open, extensible foundation for further exploration in relational dynamics and emergent geometry.

References

1. Alexander, C. (2002). The Nature of Order: An Essay on the Art of Building and the Nature of the Universe (Books 1–4). Center for Environmental Structure.
2. Wheeler, J. A. (1990). Information, physics, quantum: The search for links. In Complexity, Entropy, and the Physics of Information (pp. 3–28). Addison-Wesley.
3. Rovelli, C. (2004). Quantum Gravity. Cambridge University Press.
4. Konopka, T., Markopoulou, F., & Smolin, L. (2006). Quantum Graphity. arXiv preprint hep-th/0611197.
5. Clarke, E. (1943). Circuit Analysis of A-C Power Systems, Vol. I: Symmetrical and Related Components. John Wiley & Sons.
6. Penrose, R. (2010). Cycles of Time: An Extraordinary New View of the Universe. Bodley Head.
