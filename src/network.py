import numpy as np
from .constants import PHI
from .node import PreGeometricNode


class PreGeometricNetwork:
    """1D closed ring of coupled 3+1 nodes for conservation & shock benchmarks."""

    def __init__(self, num_nodes: int = 5):
        self.nodes = [PreGeometricNode(i) for i in range(num_nodes)]
        self.num_nodes = num_nodes
        self.amplitudes = []
        self.conservation_errors = []

    def run(self, steps: int = 200) -> None:
        for t in range(steps):
            shock = 8.5 if t == 50 else 0.2 * np.sin(0.1 * t)
            if t == 100 and self.num_nodes > 2:
                self.nodes[2].apply_scar(t, paradox_mag=1.5)

            clarke_vecs = [n.clarke_transform() for n in self.nodes]
            for idx, node in enumerate(self.nodes):
                left_alpha = clarke_vecs[(idx - 1) % self.num_nodes][0]
                right_alpha = clarke_vecs[(idx + 1) % self.num_nodes][0]
                left_w = self.nodes[(idx - 1) % self.num_nodes].weights[0]
                right_w = self.nodes[(idx + 1) % self.num_nodes].weights[0]

                coupling = 0.15 * (left_alpha * left_w + right_alpha * right_w)
                local_shock = shock if idx == min(2, self.num_nodes - 1) else 0.0
                node.step(external_input=local_shock + coupling)

            amps = [float(np.hypot(*n.clarke_transform())) for n in self.nodes]
            self.amplitudes.append(amps)
            err = max(
                abs((float(np.sum(n.weights)) + n.delta) - 1.0) for n in self.nodes
            )
            self.conservation_errors.append(err)


class PreGeometricLattice2D:
    """2D pre-geometric lattice testing wavepacket deflection around TUM Scars."""

    def __init__(self, size: int = 15, add_central_mass: bool = False):
        self.size = size
        self.grid = [
            [PreGeometricNode(r * size + c) for c in range(size)]
            for r in range(size)
        ]

        if add_central_mass:
            mid = size // 2
            for r in range(mid - 1, mid + 2):
                for c in range(mid - 1, mid + 2):
                    for _ in range(12):
                        self.grid[r][c].apply_scar(step=0, paradox_mag=2.0)

    def run_lensing_test(self, steps: int = 35) -> tuple[np.ndarray, list[float]]:
        centroid_rows = []
        energy_map = np.zeros((self.size, self.size), dtype=np.float64)
        pulse_row = 4

        for t in range(steps):
            front_col = min(self.size - 2, 1 + int(t * 0.4))
            amps = np.array(
                [
                    [
                        np.hypot(*self.grid[r][c].clarke_transform())
                        for c in range(self.size)
                    ]
                    for r in range(self.size)
                ]
            )

            for r in range(self.size):
                for c in range(self.size):
                    neighbors = []
                    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                        nr, nc = (r + dr) % self.size, (c + dc) % self.size
                        asymmetry = (
                            self.grid[nr][nc].weights[0]
                            - self.grid[nr][nc].weights[1]
                        )
                        neighbors.append(amps[nr, nc] * (1.0 + 18.0 * asymmetry))

                    coupling = 0.08 * sum(neighbors)
                    pulse = (
                        3.2
                        if (c == front_col and abs(r - pulse_row) <= 1 and t < 28)
                        else 0.0
                    )
                    self.grid[r][c].step(external_input=coupling + pulse)

            if 10 <= t <= 30:
                col_slice = amps[:, front_col]
                excess = np.maximum(0.0, col_slice - np.median(amps))
                if np.sum(excess) > 1e-6:
                    centroid_rows.append(
                        float(np.sum(np.arange(self.size) * excess) / np.sum(excess))
                    )
            energy_map += amps

        return energy_map / steps, centroid_rows


class SeedUniverseSimulation:
    """Simulates a 1.0000 seed node unfolding into a multi-node universe and cycling back."""

    def __init__(self, max_nodes: int = 27):
        self.nodes = [PreGeometricNode(0)]
        self.node_scales = [1.0]
        self.max_nodes = max_nodes

        self.history_node_count = []
        self.history_global_potential = []
        self.history_phi_capacity = []
        self.history_clarke_radius = []
        self.history_ejects = []

    def step_cycle(self, total_steps: int = 150) -> None:
        block_len = total_steps // 3

        for t in range(total_steps):
            block_idx = min(2, t // block_len)
            phi_scale = PHI ** (block_idx - 1)
            drive = 0.65 * phi_scale * (1.0 + 0.5 * np.sin(2.0 * np.pi * t / block_len))

            if t == 2 * block_len:
                self.nodes[0].apply_scar(step=t, paradox_mag=1.8)

            prev_ejects = sum(int(np.sum(n.eject_counts)) for n in self.nodes)
            n_active = len(self.nodes)
            clarke_vecs = [n.clarke_transform() for n in self.nodes]

            for i, node in enumerate(self.nodes):
                neighbor_pull = 0.12 * clarke_vecs[(i - 1) % n_active][0]
                node.step(external_input=(drive / np.sqrt(n_active)) + neighbor_pull)

            new_ejects = (
                sum(int(np.sum(n.eject_counts)) for n in self.nodes) - prev_ejects
            )

            # Expansion Event: Spawn new 3+1 offspring nodes while conserving 1.0000
            if (
                new_ejects >= 2
                and len(self.nodes) < self.max_nodes
                and t < total_steps - 25
            ):
                parent_idx = len(self.nodes) % n_active
                child = PreGeometricNode(len(self.nodes))
                child.weights = self.nodes[parent_idx].weights.copy()

                half_share = self.node_scales[parent_idx] * 0.5
                self.node_scales[parent_idx] = half_share
                self.node_scales.append(half_share)
                self.nodes.append(child)

            # Airlock Flush & Contraction at the end of the master cycle
            if t >= total_steps - 20 and len(self.nodes) > 3:
                reclaimed = self.node_scales.pop()
                self.nodes.pop()
                self.node_scales[0] += reclaimed

            total_potential = sum(
                scale * (float(np.sum(n.weights)) + n.delta)
                for scale, n in zip(self.node_scales, self.nodes)
            )
            mean_radius = float(
                np.mean([np.hypot(*n.clarke_transform()) for n in self.nodes])
            )

            self.history_node_count.append(len(self.nodes))
            self.history_global_potential.append(total_potential)
            self.history_phi_capacity.append(len(self.nodes) * phi_scale)
            self.history_clarke_radius.append(mean_radius)
            self.history_ejects.append(new_ejects)


class EmergentSpace3D:
    """Coordinate-free 3+1 network demonstrating 3D space emerging from symmetry breaking."""

    def __init__(self, num_nodes: int = 36):
        self.num_nodes = num_nodes
        self.nodes = [PreGeometricNode(i) for i in range(num_nodes)]
        self.links = {
            i: [
                (i - 2) % num_nodes,
                (i - 1) % num_nodes,
                (i + 1) % num_nodes,
                (i + 2) % num_nodes,
            ]
            for i in range(num_nodes)
        }

    @staticmethod
    def clarke_3d(node: PreGeometricNode) -> np.ndarray:
        """Full 3D orthogonal Clarke projection (alpha, beta, zero-sequence gamma_0)."""
        baseline = (1.0 - node.delta) / 3.0
        s = node.coords.real * (node.weights / baseline)
        alpha = s[0]
        beta = (s[1] - s[2]) / np.sqrt(3.0)
        gamma_0 = (s[0] + s[1] + s[2]) / np.sqrt(3.0)
        return np.array([alpha, beta, gamma_0], dtype=np.float64)

    def run_symmetry_break(self, steps: int = 120) -> dict:
        """Evolve symmetric point state, inject Node-0 scar, and measure 3D unfolding."""
        for _ in range(steps // 2):
            positions = [self.clarke_3d(n) for n in self.nodes]
            for i, n in enumerate(self.nodes):
                peer_signal = float(np.mean([positions[p][0] for p in self.links[i]]))
                n.step(external_input=0.35 * peer_signal)

        pos_before = np.array([self.clarke_3d(n) for n in self.nodes])
        spread_before = float(np.mean(np.std(pos_before, axis=0)))

        for _ in range(15):
            self.nodes[0].apply_scar(step=steps // 2, paradox_mag=2.0)

        for _ in range(steps // 2, steps):
            positions = [self.clarke_3d(n) for n in self.nodes]
            for i, n in enumerate(self.nodes):
                peer_signal = float(np.mean([positions[p][0] for p in self.links[i]]))
                n.step(external_input=0.35 * peer_signal)

        pos_after = np.array([self.clarke_3d(n) for n in self.nodes])
        spread_after = float(np.mean(np.std(pos_after, axis=0)))
        max_err = max(
            abs((float(np.sum(n.weights)) + n.delta) - 1.0) for n in self.nodes
        )

        return {
            "pos_before": pos_before,
            "pos_after": pos_after,
            "spread_before": round(spread_before, 6),
            "spread_after": round(spread_after, 6),
            "max_conservation_error": float(max_err),
        }
