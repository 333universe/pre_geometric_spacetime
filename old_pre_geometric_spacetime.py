import numpy as np

# Fundamental Irrational & Pre-Geometric Constants
PHI = (1 + np.sqrt(5)) / 2
SQRT_PHI = np.sqrt(PHI)
VALVE_THRESHOLD = np.pi * PHI
DELTA = 0.0001  # Primary Cut: Catalytic Defect Parameter
GOLDEN_SPIN = (2 - PHI) * 2 * np.pi
TORQUE_SCREW = np.pi + 1 / PHI


class PreGeometricNode:
    """A single 3+1 pre-geometric unit: 0.0001 Observer + 3x 0.3333 Relational Cores."""

    def __init__(self, node_id: int):
        self.id = node_id
        self.delta = DELTA
        # Theorem 1: 3 * W_k + delta = 1.0000
        self.weights = np.array([(1.0 - DELTA) / 3.0] * 3, dtype=np.float64)
        # Initial 120-degree Z3 triadic phase states
        self.coords = np.array([
            np.exp(1j * 0.0),
            np.exp(1j * 2 * np.pi / 3),
            np.exp(1j * 4 * np.pi / 3)
        ], dtype=np.complex128)
        self.tilt = np.zeros(3, dtype=np.float64)
        self.tilt_history = [[] for _ in range(3)]
        self.entropy = np.zeros(3, dtype=np.float64)
        self.damping = np.full(3, 0.98)
        self.retention = np.full(3, 0.138)
        self.scars = []
        self.eject_counts = np.zeros(3, dtype=int)

    def clarke_transform(self):
        """Emergent 2D Metric Projection (alpha, beta) from internal Z3 states."""
        baseline = (1.0 - self.delta) / 3.0
        s = self.coords.real * (self.weights / baseline)
        alpha = s[0]
        beta = (s[1] - s[2]) / np.sqrt(3)
        return alpha, beta

    def apply_scar(self, step: int, paradox_mag: float):
        """TUM Geometric Scar Operator: permanently breaks Z3 symmetry while conserving trace."""
        drift = min(0.002, paradox_mag * 0.001)
        if self.weights[1] - drift > 0.05:
            self.weights[0] += drift
            self.weights[1] -= drift
            epsilon = 1.0 - (np.sum(self.weights) + self.delta)
            self.scars.append((step, round(epsilon, 12)))

    def step(self, external_input: float = 0.0):
        phases = np.array([0.0, 2 * np.pi / 3, 4 * np.pi / 3])
        loads = external_input * np.cos(phases)

        for i in range(3):
            # 1. Irrational Rotation + Residual Tilt
            theta = GOLDEN_SPIN + TORQUE_SCREW + self.tilt[i]
            rotated = self.coords[i] * np.exp(1j * theta)

            # 2. Kepler Depth Compression
            pinched = rotated / SQRT_PHI

            # 3. Entropy Accumulation driven by load + irreducible delta gradient
            self.entropy[i] += abs(loads[i]) + (self.delta * 100.0)

            if self.entropy[i] >= VALVE_THRESHOLD:
                # EJECT: Quantized pressure release around Z3 ring
                self.eject_counts[i] += 1
                phase_angle = np.angle(pinched)
                self.tilt[i] = phase_angle * self.retention[i]
                self.coords[i] = np.exp(1j * self.tilt[i])

                bleed = (self.entropy[i] - VALVE_THRESHOLD) * 0.5
                self.entropy[i] = 0.0
                self.entropy[(i + 1) % 3] += bleed
            else:
                # RESONATING: Unit-hull normalization
                self.coords[i] = pinched / np.abs(pinched)
                self.tilt[i] *= self.damping[i]

            # 4. Sliding-Window Predictive Damping
            self.tilt_history[i].append(self.tilt[i])
            if len(self.tilt_history[i]) > 5:
                self.tilt_history[i].pop(0)
            if len(self.tilt_history[i]) == 5:
                var = np.var(self.tilt_history[i])
                if var > 0.035:
                    self.damping[i] = max(0.86, self.damping[i] - 0.015)
                    self.retention[i] = max(0.08, self.retention[i] - 0.006)
                else:
                    self.damping[i] = min(0.98, self.damping[i] + 0.005)
                    self.retention[i] = min(0.138, self.retention[i] + 0.002)


class PreGeometricNetwork:
    """Coupled network of 3+1 nodes testing emergent geometry and scar curvature."""

    def __init__(self, num_nodes: int = 5):
        self.nodes = [PreGeometricNode(i) for i in range(num_nodes)]
        self.num_nodes = num_nodes
        self.amplitudes = []
        self.conservation_errors = []

    def run(self, steps: int = 200):
        for t in range(steps):
            shock = 8.5 if t == 50 else 0.2 * np.sin(0.1 * t)
            if t == 100:
                self.nodes[2].apply_scar(t, paradox_mag=1.5)

            clarke_vecs = [n.clarke_transform() for n in self.nodes]
            for idx, node in enumerate(self.nodes):
                left_alpha = clarke_vecs[(idx - 1) % self.num_nodes][0]
                right_alpha = clarke_vecs[(idx + 1) % self.num_nodes][0]
                left_w = self.nodes[(idx - 1) % self.num_nodes].weights[0]
                right_w = self.nodes[(idx + 1) % self.num_nodes].weights[0]

                # Asymmetric coupling weighted by local scar curvature
                coupling = 0.15 * (left_alpha * left_w + right_alpha * right_w)
                local_shock = shock if idx == 2 else 0.0
                node.step(external_input=local_shock + coupling)

            amps = [np.hypot(*n.clarke_transform()) for n in self.nodes]
            self.amplitudes.append(amps)
            err = max(abs((np.sum(n.weights) + n.delta) - 1.0) for n in self.nodes)
            self.conservation_errors.append(err)


if __name__ == "__main__":
    net = PreGeometricNetwork(num_nodes=5)
    net.run(steps=200)
    amps_arr = np.array(net.amplitudes)

    print(f"Max Conservation Error:   {max(net.conservation_errors):.12f}")
    print(f"Peak Amplitude (Shock):   {np.max(amps_arr):.4f}")
    print(f"Scarred Node Mean Amp:    {np.mean(amps_arr[101:, 2]):.4f}")
    print(f"Unscarred Node Mean Amp:  {np.mean(amps_arr[101:, 0]):.4f}")
    print(f"Node 2 Weights Post-Scar: {net.nodes[2].weights}")
