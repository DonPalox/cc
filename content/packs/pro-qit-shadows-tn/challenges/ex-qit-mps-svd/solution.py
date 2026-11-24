import numpy as np


def statevector_to_mps(
    psi: np.ndarray, n_qubits: int, max_bond: int | None = None
) -> list[np.ndarray]:
    rem = np.asarray(psi, dtype=complex).reshape(1, 2 ** n_qubits)
    bond_l = 1
    tensors: list[np.ndarray] = []
    for q in range(n_qubits - 1):
        mat = rem.reshape(bond_l * 2, 2 ** (n_qubits - 1 - q))
        u, s, vh = np.linalg.svd(mat, full_matrices=False)
        nonzero = int(np.sum(s > 1e-12))
        k = max(1, nonzero)
        if max_bond is not None:
            k = min(max_bond, k)
        u_k = u[:, :k]
        rem = np.diag(s[:k]) @ vh[:k, :]
        tensors.append(u_k.reshape(bond_l, 2, k))
        bond_l = k
    tensors.append(rem.reshape(bond_l, 2, 1))
    return tensors


def mps_to_statevector(mps: list[np.ndarray]) -> np.ndarray:
    acc = np.array([[1.0]], dtype=complex)
    for tensor in mps:
        acc = np.tensordot(acc, tensor, axes=([-1], [0]))
    return acc.reshape(-1)


def middle_cut_entropy(psi: np.ndarray, n_qubits: int) -> float:
    left_q = n_qubits // 2
    mat = np.asarray(psi, dtype=complex).reshape(2 ** left_q, 2 ** (n_qubits - left_q))
    s = np.linalg.svd(mat, compute_uv=False)
    probs = (s ** 2)
    probs = probs[probs > 1e-12]
    if len(probs) == 0:
        return 0.0
    probs = probs / np.sum(probs)
    return float(-np.sum(probs * np.log2(probs)))
