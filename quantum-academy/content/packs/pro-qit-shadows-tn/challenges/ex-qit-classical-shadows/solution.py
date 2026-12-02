import math
import numpy as np


def pauli_shadow_1q(basis: str, outcome: int) -> np.ndarray:
    s = 1.0 / math.sqrt(2.0)
    sign = 1.0 if outcome == 0 else -1.0
    if basis == "Z":
        ket = np.array([1.0, 0.0], dtype=complex) if outcome == 0 else np.array([0.0, 1.0], dtype=complex)
    elif basis == "X":
        ket = np.array([s, sign * s], dtype=complex)
    elif basis == "Y":
        ket = np.array([s, 1j * sign * s], dtype=complex)
    else:
        raise ValueError(f"Unknown basis {basis}")
    return 3.0 * np.outer(ket, ket.conj()) - np.eye(2, dtype=complex)


def shadow_pauli_expectation(
    snapshots: list[tuple[str, list[int]]], pauli_str: str
) -> float:
    vals = []
    for basis_str, bits in snapshots:
        prod = 1.0
        for q, p_char in enumerate(pauli_str):
            if p_char == "I":
                continue
            if basis_str[q] != p_char:
                prod = 0.0
                break
            prod *= 3.0 * (1.0 if bits[q] == 0 else -1.0)
        vals.append(prod)
    return float(np.mean(vals)) if vals else 0.0


def median_of_means(samples: list[float], num_groups: int) -> float:
    chunks = np.array_split(np.asarray(samples, dtype=float), num_groups)
    return float(np.median([np.mean(c) for c in chunks]))
