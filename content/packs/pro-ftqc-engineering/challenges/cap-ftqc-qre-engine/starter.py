import math


def estimate_surface_qre(
    n_logical: int,
    t_gates: float,
    p_phys: float,
    target_err: float = 0.01,
    t_cycle_us: float = 1.0,
    p_th: float = 0.01,
) -> dict[str, float | int]:
    # TODO: compute distance, algo_qubits, factory_qubits, total_qubits, runtime_hours
    return {
        "distance": 3,
        "algo_qubits": 0,
        "factory_qubits": 0,
        "total_qubits": 0,
        "runtime_hours": 0.0,
    }


def estimate_qldpc_qre(
    n_logical: int, t_gates: float, surface_d: int
) -> dict[str, float | int]:
    # TODO: compute Gross-code blocks, algo_qubits, cultivation_qubits, total_qubits
    return {
        "blocks": 0,
        "algo_qubits": 0,
        "cultivation_qubits": 0,
        "total_qubits": 0,
    }
