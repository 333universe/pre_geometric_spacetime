import numpy as np
from .network import (
    PreGeometricNetwork,
    PreGeometricLattice2D,
    SeedUniverseSimulation,
)


def evaluate_1d_network(net: PreGeometricNetwork) -> dict:
    """Summarize conservation, shock containment, and scar effects on a 1D ring."""
    amps = np.array(net.amplitudes)
    mid_idx = min(2, net.num_nodes - 1)
    return {
        "max_conservation_error": float(max(net.conservation_errors)),
        "peak_shock_amplitude": float(np.max(amps)),
        "scarred_node_mean_amp": float(np.mean(amps[101:, mid_idx])),
        "unscarred_node_mean_amp": float(np.mean(amps[101:, 0])),
        "post_scar_weights": net.nodes[mid_idx].weights.round(6).tolist(),
    }


def evaluate_2d_lensing(size: int = 15, steps: int = 35) -> dict:
    """Run control vs. scarred 2D lattices and compute net geodesic deflection."""
    flat_lattice = PreGeometricLattice2D(size=size, add_central_mass=False)
    curved_lattice = PreGeometricLattice2D(size=size, add_central_mass=True)

    _, flat_path = flat_lattice.run_lensing_test(steps=steps)
    _, curved_path = curved_lattice.run_lensing_test(steps=steps)

    flat_final = float(np.mean(flat_path[-5:]))
    curved_final = float(np.mean(curved_path[-5:]))
    return {
        "flat_final_row": round(flat_final, 4),
        "scarred_final_row": round(curved_final, 4),
        "net_inward_deflection": round(curved_final - flat_final, 4),
    }


def evaluate_seed_cycle(max_nodes: int = 27, steps: int = 150) -> dict:
    """Evaluate dynamic expansion and airlock flush from a single 1.0000 seed."""
    sim = SeedUniverseSimulation(max_nodes=max_nodes)
    sim.step_cycle(total_steps=steps)
    max_dev = max(abs(p - 1.0) for p in sim.history_global_potential)
    return {
        "initial_nodes": 1,
        "peak_expanded_nodes": int(max(sim.history_node_count)),
        "post_flush_nodes": int(sim.history_node_count[-1]),
        "max_conservation_deviation": float(max_dev),
    }

