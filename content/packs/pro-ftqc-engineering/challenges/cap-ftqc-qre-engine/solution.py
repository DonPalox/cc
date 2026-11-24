import math


def estimate_surface_qre(
    n_logical: int,
    t_gates: float,
    p_phys: float,
    target_err: float = 0.01,
    t_cycle_us: float = 1.0,
    p_th: float = 0.01,
) -> dict[str, float | int]:
    per_op = target_err / (3.0 * float(t_gates) * float(n_logical))
    d = 3
    while 0.1 * ((p_phys / p_th) ** ((d + 1) / 2.0)) > per_op:
        d += 2
    algo_qubits = math.ceil(1.5 * n_logical * 2 * d * d)
    p_magic_1 = 35.0 * (p_phys ** 3)
    n_levels = 1 if p_magic_1 <= (target_err / float(t_gates)) else 2
    factory_qubits = (16 if n_levels == 1 else 64) * (2 * d * d)
    total_qubits = algo_qubits + factory_qubits
    runtime_hours = (float(t_gates) * d * t_cycle_us * 1e-6) / 3600.0
    return {
        "distance": d,
        "algo_qubits": algo_qubits,
        "factory_qubits": factory_qubits,
        "total_qubits": total_qubits,
        "runtime_hours": float(runtime_hours),
    }


def estimate_qldpc_qre(
    n_logical: int, t_gates: float, surface_d: int
) -> dict[str, float | int]:
    blocks = math.ceil(n_logical / 12)
    algo_qubits = blocks * 288 * 2
    cultivation_qubits = 4 * 2 * (surface_d ** 2)
    return {
        "blocks": blocks,
        "algo_qubits": algo_qubits,
        "cultivation_qubits": cultivation_qubits,
        "total_qubits": algo_qubits + cultivation_qubits,
    }
