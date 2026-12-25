# Appendix A: Formal Mathematical Specification of the 3+1 Pre-Geometric Substrate

## 1. The Undifferentiated Source (State Space & Conservation)
Let the unmanifest potential be represented by a normalized Hilbert space $\mathcal{H}_0$ and a unit-trace state operator $\rho_0$:

$$\text{Tr}(\rho_0) = \mathcal{P}_{\text{total}} = 1$$

In this pre-geometric state, the system possesses complete permutation symmetry ($S_3$ invariance). Because all observables commute with $\rho_0$, the Hamiltonian generator of change vanishes ($[H_0, \rho_0] = 0$), yielding zero evolution and zero spatial metric.

## 2. The Primary Cut (Asymmetric Projection & The Flawed Mirror)
The first structural event is an **asymmetric orthogonal projection** partitioning $\mathcal{H}_0$ into an unencumbered observer channel ($\mathcal{H}_{\text{obs}}$) and an active relational field ($\mathcal{H}_{\text{field}}$):

$$\mathcal{H}_0 = \mathcal{H}_{\text{obs}} \oplus \mathcal{H}_{\text{field}}$$

Defined by the **Catalytic Defect Parameter** $\delta \in (0, 1)$ (instantiated in the kernel as $\delta = 10^{-4}$):
* **Observer Subspace (Stator Needle):** $\Phi_{\text{Needle}} = \text{Tr}(\Pi_{\text{obs}} \rho_0) = \delta = 0.0001$
* **Reflected Field Subspace:** $\mathcal{P}_{\text{field}} = \text{Tr}(\Pi_{\text{field}} \rho_0) = 1 - \delta = 0.9999$

## 3. The Triadic Partition ($\mathbb{Z}_3$ Relational Algebra)
$\mathcal{H}_{\text{field}}$ decomposes into three coupled degrees of freedom governed by the cyclic group $\mathbb{Z}_3 = \{0, 1, 2\}$:

$$\mathcal{H}_{\text{field}} = \mathcal{H}_\alpha \otimes \mathcal{H}_\beta \otimes \mathcal{H}_\gamma$$

The baseline weight vector $\mathbf{W}^{(0)} = (W_\alpha, W_\beta, W_\gamma)$ satisfies the **3+1 Conservation Law**:

$$\sum_{k \in \{\alpha, \beta, \gamma\}} W_k + \delta = 1, \qquad W_k^{(0)} = \frac{1 - \delta}{3} = 0.3333$$

## 4. The Irrational Evolution Operator
Each discrete causal tick $t \to t+1$ acts on the complex core states $z_k(t) \in \mathbb{C}$ via a norm-bounded **Irrational Compression-Rotation Operator**:

$$z_k(t+1) = \mathcal{N}\!\left( \frac{z_k(t)}{\sqrt{\varphi}} \, \exp\!\Big(i \big[(2-\varphi)2\pi + \pi + \varphi^{-1} + \tau_k(t)\big]\Big) \right)$$

## 5. Emergent Metric Projection & Curvature Defects
Spatial geometry emerges as a 2D Euclidean projection $\mathcal{M}_2 \cong \mathbb{R}^2$ via the **Clarke Isometry** applied to $s_k = \text{Re}(z_k)$:

$$\begin{pmatrix} \alpha(t) \\ \beta(t) \end{pmatrix} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \frac{1}{\sqrt{3}} & -\frac{1}{\sqrt{3}} \end{pmatrix} \begin{pmatrix} s_\alpha(t) \\ s_\beta(t) \\ s_\gamma(t) \end{pmatrix}$$

Logical contradictions trigger the **TUM Geometric Scar Operator** $\hat{\mathcal{S}}(\varepsilon)$, permanently breaking $\mathbb{Z}_3$ weight symmetry ($W_\alpha \mapsto W_\alpha + \Delta\varepsilon, \; W_\beta \mapsto W_\beta - \Delta\varepsilon$) while keeping $\sum W_k + \delta = 1$ invariant.
