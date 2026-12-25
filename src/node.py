import numpy as np
from .constants import (
    SQRT_PHI,
    VALVE_THRESHOLD,
    DELTA,
    GOLDEN_SPIN,
    TORQUE_SCREW,
)


class PreGeometricNode:
    """Single 3+1 pre-geometric unit: 0.0001 Observer + 3x 0.3333 Relational Cores."""

    def __init__(self, node_id: int, delta: float = DELTA):
        self.id = node_id
        self.delta = delta
        # Theorem 1: 3 * W_k + delta = 1.0000
        self.weights = np.array([(1.0 - delta) / 3.0] * 3, dtype=np.float64)
        # Initial 120-degree Z3 triadic phase states
        self.coords = np.array(
            [
                np.exp(1j * 0.0),
                np.exp(1j * 2.0 * np.pi / 3.0),
                np.exp(1j * 4.0 * np.pi / 3.0),
            ],
            dtype=np.complex128,
        )
        self.tilt = np.zeros(3, dtype=np.float64)
        self.tilt_history = [[] for _ in range(3)]
        self.entropy = np.zeros(3, dtype=np.float64)
        self.damping = np.full(3, 0.98)
        self.retention = np.full(3, 0.138)
        self.scars = []
        self.eject_counts = np.zeros(3, dtype=int)

    def clarke_transform(self) -> tuple[float, float]:
        """Emergent 2D Metric Projection (alpha, beta) from internal Z3 states."""
        baseline = (1.0 - self.delta) / 3.0
        s = self.coords.real * (self.weights / baseline)
        alpha = float(s[0])
        beta = float((s[1] - s[2]) / np.sqrt(3.0))
        return alpha, beta

    def apply_scar(self, step: int, paradox_mag: float) -> None:
        """TUM Geometric Scar Operator: breaks Z3 symmetry while conserving trace."""
        drift = min(0.002, paradox_mag * 0.001)
        if self.weights[1] - drift > 0.05:
            self.weights[0] += drift
            self.weights[1] -= drift
            epsilon = 1.0 - (float(np.sum(self.weights)) + self.delta)
            self.scars.append((step, round(epsilon, 12)))

    def step(self, external_input: float = 0.0) -> None:
        """Advance one causal tick across all three coupled Z3 cores."""
        phases = np.array([0.0, 2.0 * np.pi / 3.0, 4.0 * np.pi / 3.0])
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
                phase_angle = float(np.angle(pinched))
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
            self.tilt_history[i].append(float(self.tilt[i]))
            if len(self.tilt_history[i]) > 5:
                self.tilt_history[i].pop(0)
            if len(self.tilt_history[i]) == 5:
                var = float(np.var(self.tilt_history[i]))
                if var > 0.035:
                    self.damping[i] = max(0.86, self.damping[i] - 0.015)
                    self.retention[i] = max(0.08, self.retention[i] - 0.006)
                else:
                    self.damping[i] = min(0.98, self.damping[i] + 0.005)
                    self.retention[i] = min(0.138, self.retention[i] + 0.002)
