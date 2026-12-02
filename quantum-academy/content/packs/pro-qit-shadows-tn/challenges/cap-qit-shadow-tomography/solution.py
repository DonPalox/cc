import math
import numpy as np


def _shadow_1q(basis: str, outcome: int) -> np.ndarray:
    s = 1.0 / math.sqrt(2.0)
    sign = 1.0 if outcome == 0 else -1.0
    if basis == "Z":
        ket = np.array([1.0, 0.0], dtype=complex) if outcome == 0 else np.array([0.0, 1.0], dtype=complex)
    elif basis == "X":
        ket = np.array([s, sign * s], dtype=complex)
    elif basis == "Y":
        ket = np.array([s, 1j * sign * s], dtype=complex)
    else:
        raise ValueError(f"Invalid basis: {basis}")
    return 3.0 * np.outer(ket, ket.conj()) - np.eye(2, dtype=complex)


def sample_pauli_shadows(
    statevector: np.ndarray, n_qubits: int, num_shots: int, seed: int = 7
) -> list[tuple[str, list[int]]]:
    h_gate = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex) / math.sqrt(2.0)
    sdg = np.array([[1.0, 0.0], [0.0, -1j]], dtype=complex)
    rots = {"X": h_gate, "Y": h_gate @ sdg, "Z": np.eye(2, dtype=complex)}
    bases = ["X", "Y", "Z"]
    rng = np.random.default_rng(seed)
    dim = 2 ** n_qubits
    psi = np.asarray(statevector, dtype=complex)

    snapshots: list[tuple[str, list[int]]] = []
    for _ in range(num_shots):
        b_chars = [bases[int(idx)] for idx in rng.integers(0, 3, size=n_qubits)]
        u_tot = rots[b_chars[0]]
        for q in range(1, n_qubits):
            u_tot = np.kron(u_tot, rots[b_chars[q]])
        probs = np.abs(u_tot @ psi) ** 2
        probs /= np.sum(probs)
        out_idx = int(rng.choice(dim, p=probs))
        bits = [(out_idx >> (n_qubits - 1 - q)) & 1 for q in range(n_qubits)]
        snapshots.append(("".join(b_chars), bits))
    return snapshots


def predict_pauli_observables_mom(
    snapshots: list[tuple[str, list[int]]],
    paulis: list[str],
    num_groups: int = 10,
) -> dict[str, float]:
    out: dict[str, float] = {}
    for p_str in paulis:
        vals = []
        for b_str, bits in snapshots:
            prod = 1.0
            for q, pc in enumerate(p_str):
                if pc == "I":
                    continue
                if b_str[q] != pc:
                    prod = 0.0
                    break
                prod *= 3.0 * (1.0 if bits[q] == 0 else -1.0)
            vals.append(prod)
        chunks = np.array_split(np.asarray(vals, dtype=float), num_groups)
        out[p_str] = float(np.median([np.mean(c) for c in chunks]))
    return out


def estimate_2q_purity_ustat(
    snapshots: list[tuple[str, list[int]]], qubits: tuple[int, int]
) -> float:
    qa, qb = qubits
    n = len(snapshots)
    if n < 2:
        return 0.0
    total_mat = np.zeros((4, 4), dtype=complex)
    diag_sq_sum = 0.0
    for b_str, bits in snapshots:
        ra = _shadow_1q(b_str[qa], bits[qa])
        rb = _shadow_1q(b_str[qb], bits[qb])
        rab = np.kron(ra, rb)
        total_mat = total_mat + rab
        diag_sq_sum += float(np.real(np.trace(rab @ rab)))
    all_pairs = float(np.real(np.trace(total_mat @ total_mat))) - diag_sq_sum
    return all_pairs / float(n * (n - 1))
