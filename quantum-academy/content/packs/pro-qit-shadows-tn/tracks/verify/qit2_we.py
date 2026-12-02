import math
import numpy as np

# 1) Choi matrix of 1Q amplitude damping (gamma = 0.3): verify J >= 0 and Tr_out(J) = I/2
gamma = 0.3
K0 = np.array([[1.0, 0.0], [0.0, math.sqrt(1.0 - gamma)]], dtype=complex)
K1 = np.array([[0.0, math.sqrt(gamma)], [0.0, 0.0]], dtype=complex)

v0 = K0.reshape((-1,), order="C")
v1 = K1.reshape((-1,), order="C")
choi = 0.5 * (np.outer(v0, v0.conj()) + np.outer(v1, v1.conj()))
choi_eigs = np.linalg.eigvalsh(choi)
# For row-major vec(K) in (out, in) order, tracing out (axes 0 and 2) yields I_R / 2
tr_out = np.trace(choi.reshape(2, 2, 2, 2), axis1=0, axis2=2)
print(f"Choi eigenvalues (AD gamma=0.3): {np.round(choi_eigs, 6)}")
assert np.all(choi_eigs >= -1e-12)
assert np.allclose(tr_out, 0.5 * np.eye(2), atol=1e-12)

# 2) Partial transpose of Bell state |Phi+> has eigenvalue -0.5 (not CP!)
phi = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / math.sqrt(2.0)
rho_bell = np.outer(phi, phi.conj()).reshape(2, 2, 2, 2)
rho_pt = np.transpose(rho_bell, (2, 1, 0, 3)).reshape(4, 4)
pt_eigs = np.linalg.eigvalsh(rho_pt)
print(f"Partial-transpose Bell min eig: {float(np.min(pt_eigs)):.4f}")
assert abs(float(np.min(pt_eigs)) + 0.5) < 1e-12

# 3) Coherent over-rotation Rz(theta=0.05): diamond scaling sqrt(1.5 * r) == O(sqrt(r))
theta = 0.05
U_err = np.diag([np.exp(-0.5j * theta), np.exp(0.5j * theta)])
plus = np.array([1.0, 1.0], dtype=complex) / math.sqrt(2.0)
rho_id = np.outer(plus, plus.conj())
rho_coh = U_err @ rho_id @ U_err.conj().T
d_diam = 0.5 * float(np.sum(np.linalg.svd(rho_coh - rho_id, compute_uv=False)))
r_avg = (2.0 / 3.0) * (math.sin(theta / 2.0) ** 2)
print(f"Coherent theta=0.05: r_avg={r_avg:.6e}, half_diamond={d_diam:.6f}, sqrt(1.5*r)={math.sqrt(1.5 * r_avg):.6f}")
assert abs(d_diam - math.sin(theta / 2.0)) < 1e-12
assert abs(d_diam - math.sqrt(1.5 * r_avg)) < 1e-12

# 4) Helstrom optimal discrimination between equiprobable |0> and |+>
ket0 = np.array([1.0, 0.0], dtype=complex)
rho0 = np.outer(ket0, ket0.conj())
lam = 0.5 * (rho0 - rho_id)
p_helstrom = 0.5 * (1.0 + float(np.sum(np.abs(np.linalg.eigvalsh(lam)))))
print(f"Helstrom P_succ(|0>, |+>) = {p_helstrom:.6f}")
assert abs(p_helstrom - 0.5 * (1.0 + 1.0 / math.sqrt(2.0))) < 1e-12
