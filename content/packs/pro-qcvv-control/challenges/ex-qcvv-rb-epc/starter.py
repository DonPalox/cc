import math
import numpy as np


def fit_rb_decay(
    lengths: list[int], survivals: list[float], b_asymp: float = 0.5
) -> float:
    # TODO: fit F(m) = A * p^m + b_asymp and return p in [0, 1]
    return 0.0


def epc_from_p(p: float, dim: int = 2) -> float:
    # TODO: return ((dim - 1) / dim) * (1 - p)
    return 0.0


def interleaved_gate_epc(p_ref: float, p_int: float, dim: int = 2) -> float:
    # TODO: return ((dim - 1) / dim) * (1 - p_int / p_ref)
    return 0.0
