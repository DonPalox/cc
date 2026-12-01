import math
import numpy as np


def sequential_mps_bonds(psi: np.ndarray, n_qubits: int, tol: float = 1e-10) -> list[int]:
    rem = psi.reshape(1, 2 ** n_qubits)
    bond_l = 1
    bonds = []
    for q in range(n_qubits - 1):
        mat = rem.reshape(bond_l * 2, 2 ** (n_qubits - 1 - q))
        _, s, vh = np.linalg.svd(mat, full_matrices=False)
        keep = int(np.sum(s > tol))
        bonds.append(keep)
        rem = np.diag(s[:keep]) @ vh[:keep, :]
        bond_l = keep
    return bonds


# 1) 6-qubit GHZ state -> Area-Law MPS with exact bonds [2, 2, 2, 2, 2]
n_q = 6
psi_ghz = np.zeros(2 ** n_q, dtype=complex)
psi_ghz[0] = 1.0 / math.sqrt(2.0)
psi_ghz[-1] = 1.0 / math.sqrt(2.0)
bonds_ghz = sequential_mps_bonds(psi_ghz, n_q)

mat_ghz_mid = psi_ghz.reshape(8, 8)
_, s_ghz, _ = np.linalg.svd(mat_ghz_mid, full_matrices=False)
p_ghz = (s_ghz[s_ghz > 1e-12]) ** 2
S_ghz = float(-np.sum(p_ghz * np.log2(p_ghz)))
print(f"GHZ-6 exact MPS bonds: {bonds_ghz}, mid-cut entropy={S_ghz:.4f} bits")
assert bonds_ghz == [2, 2, 2, 2, 2]
assert abs(S_ghz - 1.0) < 1e-10

# 2) 6-qubit Haar-random Volume-Law state + Eckart-Young exact truncation error check
rng = np.random.default_rng(42)
psi_haar = rng.normal(size=2 ** n_q) + 1j * rng.normal(size=2 ** n_q)
psi_haar /= np.linalg.norm(psi_haar)
mat_haar_mid = psi_haar.reshape(8, 8)
u, s_haar, vh = np.linalg.svd(mat_haar_mid, full_matrices=False)
p_haar = s_haar ** 2
S_haar = float(-np.sum(p_haar * np.log2(p_haar)))

for chi in (2, 4):
    approx = (u[:, :chi] @ np.diag(s_haar[:chi]) @ vh[:chi, :]).reshape(-1)
    l2_err = float(np.linalg.norm(psi_haar - approx) ** 2)
    discarded = float(np.sum(s_haar[chi:] ** 2))
    print(f"Haar-6 cut entropy={S_haar:.4f} bits, chi={chi}: L2_err={l2_err:.6f}, sum_discarded={discarded:.6f}")
    assert abs(l2_err - discarded) < 1e-12

assert S_haar > 2.0, "Expected 6Q Haar state center cut entropy > 2 bits"
