def surface_code_logical_err(d: int, p: float, p_th: float = 0.01) -> float:
    # TODO: return 0.1 * (p / p_th)^((d + 1) / 2)
    return 1.0


def min_distance_for_budget(
    p: float,
    total_logical_ops: float,
    target_failure: float = 0.01,
    p_th: float = 0.01,
) -> int:
    # TODO: find smallest odd d >= 3 satisfying logical_err <= target_failure / total_logical_ops
    return 3


def surface_code_patch_qubits(d: int) -> int:
    # TODO: return 2 * d^2
    return 0


def distillation_15_to_1_err(p_in: float) -> float:
    # TODO: return 35 * p_in^3
    return 1.0
