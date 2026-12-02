def surface_code_logical_err(d: int, p: float, p_th: float = 0.01) -> float:
    return float(0.1 * ((p / p_th) ** ((d + 1) / 2.0)))


def min_distance_for_budget(
    p: float,
    total_logical_ops: float,
    target_failure: float = 0.01,
    p_th: float = 0.01,
) -> int:
    budget = target_failure / float(total_logical_ops)
    d = 3
    while surface_code_logical_err(d, p, p_th) > budget:
        d += 2
    return d


def surface_code_patch_qubits(d: int) -> int:
    return int(2 * d * d)


def distillation_15_to_1_err(p_in: float) -> float:
    return float(35.0 * (p_in ** 3))
