import math
import numpy as np


def apply_2q_gate_mps(
    mps: list[np.ndarray], site: int, gate_4x4: np.ndarray, max_bond: int
) -> list[np.ndarray]:
    out = [t.copy() for t in mps]
    a = out[site]
    b = out[site + 1]
    chi_l, _, _ = a.shape
    _, _, chi_r = b.shape
    theta = np.einsum("lim,mjr->lijr", a, b)
    g4 = np.asarray(gate_4x4, dtype=complex).reshape(2, 2, 2, 2)
    theta_g = np.einsum("pqij,lijr->lpqr", g4, theta)
    mat = theta_g.reshape(chi_l * 2, 2 * chi_r)
    u, s, vh = np.linalg.svd(mat, full_matrices=False)
    total_s_norm = float(np.linalg.norm(s))
    k = min(max_bond, len(s))
    s_k = s[:k]
    trunc_norm = float(np.linalg.norm(s_k))
    if trunc_norm > 0.0:
        s_k = s_k * (total_s_norm / trunc_norm)
    out[site] = u[:, :k].reshape(chi_l, 2, k)
    out[site + 1] = (np.diag(s_k) @ vh[:k, :]).reshape(k, 2, chi_r)
    return out


def tebd_ising_evolve(
    n_qubits: int,
    j_coupling: float,
    hx_field: float,
    dt: float,
    steps: int,
    max_bond: int,
) -> list[np.ndarray]:
    zero_t = np.zeros((1, 2, 1), dtype=complex)
    zero_t[0, 0, 0] = 1.0
    mps = [zero_t.copy() for _ in range(n_qubits)]

    x_mat = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
    theta_x = dt * hx_field
    u_x = math.cos(theta_x) * np.eye(2, dtype=complex) + 1j * math.sin(theta_x) * x_mat

    theta_z = dt * j_coupling
    ep = complex(math.cos(theta_z), math.sin(theta_z))
    em = complex(math.cos(theta_z), -math.sin(theta_z))
    u_zz = np.diag([ep, em, em, ep])

    for _ in range(steps):
        for q in range(n_qubits):
            mps[q] = np.einsum("sp,lpr->lsr", u_x, mps[q])
        for q in range(0, n_qubits - 1, 2):
            mps = apply_2q_gate_mps(mps, q, u_zz, max_bond)
        for q in range(1, n_qubits - 1, 2):
            mps = apply_2q_gate_mps(mps, q, u_zz, max_bond)
    return mps


def mps_zz_expectation(mps: list[np.ndarray], site: int) -> float:
    acc = np.array([[1.0]], dtype=complex)
    for tensor in mps:
        acc = np.tensordot(acc, tensor, axes=([-1], [0]))
    psi = acc.reshape(-1)
    n = len(mps)
    probs = np.abs(psi) ** 2
    exp_val = 0.0
    for idx, pr in enumerate(probs):
        b_a = (idx >> (n - 1 - site)) & 1
        b_b = (idx >> (n - 2 - site)) & 1
        sign = 1.0 if b_a == b_b else -1.0
        exp_val += sign * float(pr)
    return float(exp_val)
