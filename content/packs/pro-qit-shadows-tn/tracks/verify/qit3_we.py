import numpy as np

# 1) Exact verification of 1-qubit Pauli channel inversion M^-1(M(rho)) == rho
rng = np.random.default_rng(123)
I2 = np.eye(2, dtype=complex)
X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
Y = np.array([[0.0, -1j], [1j, 0.0]], dtype=complex)
Z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)

basis_kets = {
    "X": [np.array([1.0, 1.0]) / np.sqrt(2.0), np.array([1.0, -1.0]) / np.sqrt(2.0)],
    "Y": [np.array([1.0, 1j]) / np.sqrt(2.0), np.array([1.0, -1j]) / np.sqrt(2.0)],
    "Z": [np.array([1.0, 0.0]), np.array([0.0, 1.0])],
}
# Test arbitrary mixed 1Q state
rho_test = 0.5 * (I2 + 0.42 * X - 0.31 * Y + 0.65 * Z)
m_rho = np.zeros((2, 2), dtype=complex)
for b in ("X", "Y", "Z"):
    for ket in basis_kets[b]:
        proj = np.outer(ket, ket.conj())
        prob = float(np.real(np.trace(proj @ rho_test)))
        m_rho += (1.0 / 3.0) * prob * proj
rho_inv = 3.0 * m_rho - float(np.real(np.trace(m_rho))) * I2
assert np.allclose(rho_inv, rho_test, atol=1e-12), "M^-1 must invert Pauli channel exactly"

# 2) Median-of-Means Pauli Shadows + U-statistic subsystem purity on |Phi+> x |0>
n_shots = 6000
bases = rng.choice(["X", "Y", "Z"], size=(n_shots, 3))
outcomes = np.zeros((n_shots, 3), dtype=int)
for i in range(n_shots):
    b0, b1, b2 = bases[i]
    if b0 == b1:
        x0 = int(rng.integers(0, 2))
        x1 = x0 if b0 in ("X", "Z") else (1 - x0)
    else:
        x0, x1 = int(rng.integers(0, 2)), int(rng.integers(0, 2))
    x2 = int(rng.integers(0, 2)) if b2 in ("X", "Y") else 0
    outcomes[i] = [x0, x1, x2]


def mom_pauli(p_str: str, k_chunks: int = 15) -> float:
    vals = np.ones(n_shots, dtype=float)
    for q, pc in enumerate(p_str):
        if pc == "I":
            continue
        match = bases[:, q] == pc
        signs = np.where(outcomes[:, q] == 0, 1.0, -1.0)
        vals *= np.where(match, 3.0 * signs, 0.0)
    chunks = np.array_split(vals, k_chunks)
    return float(np.median([np.mean(c) for c in chunks]))


est_xxi = mom_pauli("XXI")
est_yyi = mom_pauli("YYI")
est_zzi = mom_pauli("ZZI")
est_iiz = mom_pauli("IIZ")
print(f"MoM shadows: XXI={est_xxi:+.3f}, YYI={est_yyi:+.3f}, ZZI={est_zzi:+.3f}, IIZ={est_iiz:+.3f}")
assert abs(est_xxi - 1.0) < 0.15 and abs(est_yyi + 1.0) < 0.15
assert abs(est_zzi - 1.0) < 0.15 and abs(est_iiz - 1.0) < 0.15


def u_stat_purity_1q(q_idx: int) -> tuple[float, float]:
    rhos = np.zeros((n_shots, 2, 2), dtype=complex)
    for i in range(n_shots):
        ket = basis_kets[str(bases[i, q_idx])][int(outcomes[i, q_idx])]
        rhos[i] = 3.0 * np.outer(ket, ket.conj()) - I2
    rho_mean = np.mean(rhos, axis=0)
    biased = float(np.real(np.trace(rho_mean @ rho_mean)))
    diag_sum = float(np.sum(np.real(np.einsum("nij,nji->n", rhos, rhos))))
    u_stat = (n_shots * biased - diag_sum / n_shots) / (n_shots - 1)
    return u_stat, biased


p_q0, b_q0 = u_stat_purity_1q(0)
p_q2, b_q2 = u_stat_purity_1q(2)
print(f"U-stat purity q0 (Bell margin ~0.5)={p_q0:.4f}, q2 (pure |0> ~1.0)={p_q2:.4f} (biased q0={b_q0:.4f})")
assert abs(p_q0 - 0.5) < 0.05
assert abs(p_q2 - 1.0) < 0.05
assert b_q0 > p_q0
