import numpy as np

# Part A: Frobenius PSD simplex projection of an unphysical shot-noise 1Q state
I2 = np.eye(2, dtype=complex)
X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
Y = np.array([[0.0, -1j], [1j, 0.0]], dtype=complex)
Z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)

r_noisy = np.array([0.75, 0.70, 0.25], dtype=float)  # ||r|| = 1.056 > 1
rho_lin = 0.5 * (I2 + r_noisy[0] * X + r_noisy[1] * Y + r_noisy[2] * Z)
evals, evecs = np.linalg.eigh(rho_lin)
print(f"Linear QST eigenvalues (unphysical): {np.round(evals, 6)}")
assert evals[0] < 0.0, "Expected shot-noise linear QST to yield a negative eigenvalue"

# Smolin-Gambetta-Smith Euclidean simplex projection
desc_idx = np.argsort(evals)[::-1]
mu = evals[desc_idx].copy()
a = 0.0
lam = np.zeros_like(mu)
for k in range(len(mu), 0, -1):
    diff = (1.0 - float(np.sum(mu[:k]))) / k
    if mu[k - 1] + diff >= 0.0:
        lam[:k] = mu[:k] + diff
        break
rho_psd = evecs[:, desc_idx] @ np.diag(lam) @ evecs[:, desc_idx].conj().T
psd_eigs = np.linalg.eigvalsh(rho_psd)
print(f"Projected PSD eigenvalues: {np.round(psd_eigs, 6)}, Tr={np.real(np.trace(rho_psd)):.6f}")
assert np.all(psd_eigs >= -1e-12) and abs(float(np.real(np.trace(rho_psd))) - 1.0) < 1e-12

# Part B: Exact 1Q Depolarizing PTM inverse (PEC quasi-probability) for p=0.03
p = 0.03
q = 1.0 - (4.0 * p / 3.0)  # Pauli Bloch contraction factor = 0.96
R_depol = np.diag([1.0, q, q, q])
# Inverse channel E^-1 = sum eta_i P_i: eigenvalues of Pauli PTM conjugation are [1, 1, -1, -1]
eta_0 = (1.0 - p / 3.0) / q
eta_p = (-p / 3.0) / q
gamma = abs(eta_0) + 3.0 * abs(eta_p)
overhead_L10 = gamma ** (2 * 10)

# Verify R_inv @ R_depol == I4 using Walsh-Hadamard transform of etas
H4 = np.array(
    [
        [1.0, 1.0, 1.0, 1.0],
        [1.0, 1.0, -1.0, -1.0],
        [1.0, -1.0, 1.0, -1.0],
        [1.0, -1.0, -1.0, 1.0],
    ],
    dtype=float,
)
R_inv_diag = H4 @ np.array([eta_0, eta_p, eta_p, eta_p])
print(f"PEC eta_0={eta_0:.6f}, eta_xyz={eta_p:.6f}, gamma={gamma:.6f}, L=10 overhead={overhead_L10:.3f}")
assert np.allclose(R_inv_diag * np.diag(R_depol), np.ones(4), atol=1e-12)
assert abs(gamma - 1.0625) < 1e-6
assert abs(overhead_L10 - (1.0625**20)) < 1e-6
