import math
import numpy as np


def fit_rb_decay(
    lengths: list[int], survivals: list[float], b_asymp: float = 0.5
) -> float:
    x = np.asarray(lengths, dtype=float)
    y = np.log(np.clip(np.asarray(survivals, dtype=float) - b_asymp, 1e-9, None))
    slope, _ = np.polyfit(x, y, 1)
    return min(1.0, max(0.0, math.exp(float(slope))))


def epc_from_p(p: float, dim: int = 2) -> float:
    return float(((dim - 1) / float(dim)) * (1.0 - p))


def interleaved_gate_epc(p_ref: float, p_int: float, dim: int = 2) -> float:
    return float(((dim - 1) / float(dim)) * (1.0 - (p_int / p_ref)))
