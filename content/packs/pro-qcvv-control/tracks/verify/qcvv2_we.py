import math
import numpy as np
from scipy.linalg import expm

# Part A: Verify Weyl equivalence U_CNOT == (S_dg_x * Rz) x (Rx) acting with exp(-i pi/4 Z x X)
I2 = np.eye(2, dtype=complex)
X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
Z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)

U_zx90 = expm(-1j * (math.pi / 4.0) * np.kron(Z, X))
Rz_m90 = expm(+1j * (math.pi / 4.0) * Z)  # Rz(-pi/2)
Rx_m90 = expm(+1j * (math.pi / 4.0) * X)  # Rx(-pi/2)
U_synth = np.kron(Rz_m90, Rx_m90) @ U_zx90
U_cnot = np.array(
    [
        [1.0, 0.0, 0.0, 0.0],
        [0.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, 0.0, 1.0],
        [0.0, 0.0, 1.0, 0.0],
    ],
    dtype=complex,
)
fid_cnot = float(abs(np.trace(U_cnot.conj().T @ U_synth)) ** 2 / 16.0)
print(f"Weyl ZX(pi/2)->CNOT unitary fidelity: {fid_cnot:.10f}")
assert fid_cnot > 0.999999, "ZX(pi/2) with local Z/X rotations must match CNOT"

# Part B: Verify GRAPE O(M) adjoint gradient matches central finite differences on 6 slices
M = 6
dt = 0.25
H0 = 0.4 * Z
Hk = 0.5 * X
rng = np.random.default_rng(7)
u = rng.uniform(-0.8, 0.8, size=M)
U_tgt = expm(-1j * (math.pi / 4.0) * X)


def eval_fid(amps):
    u_tot = np.eye(2, dtype=complex)
    for a in amps:
        u_tot = expm(-1j * (H0 + float(a) * Hk) * dt) @ u_tot
    ov = np.trace(U_tgt.conj().T @ u_tot)
    return float(abs(ov) ** 2 / 4.0)


# O(M) forward-backward cache
u_slices = [expm(-1j * (H0 + float(a) * Hk) * dt) for a in u]
X_fwd = [np.eye(2, dtype=complex)]
for um in u_slices:
    X_fwd.append(um @ X_fwd[-1])

P_bwd = [None] * (M + 1)
P_bwd[M] = U_tgt
for m in range(M - 1, -1, -1):
    P_bwd[m] = u_slices[m].conj().T @ P_bwd[m + 1]

ov_tot = np.trace(U_tgt.conj().T @ X_fwd[M])
grad_adj = np.zeros(M)
for m in range(M):
    ev, vc = np.linalg.eigh(H0 + float(u[m]) * Hk)
    # Exact spectral Frechet derivative of exp(-i H dt) wrt Hk in eigenbasis
    Hk_eig = vc.conj().T @ Hk @ vc
    dE = ev[:, None] - ev[None, :]
    exp_ev = np.exp(-1j * ev * dt)
    factor = np.where(
        np.abs(dE) < 1e-12,
        -1j * dt * exp_ev[:, None],
        (exp_ev[:, None] - exp_ev[None, :]) / np.where(np.abs(dE) < 1e-12, 1.0, dE),
    )
    dU_m = vc @ (factor * Hk_eig) @ vc.conj().T
    d_ov = np.trace(P_bwd[m + 1].conj().T @ dU_m @ X_fwd[m])
    grad_adj[m] = float(2.0 * np.real(d_ov * np.conj(ov_tot)) / 4.0)

eps = 1e-6
grad_fd = np.zeros(M)
for m in range(M):
    up = u.copy()
    um = u.copy()
    up[m] += eps
    um[m] -= eps
    grad_fd[m] = (eval_fid(up) - eval_fid(um)) / (2.0 * eps)

max_diff = float(np.max(np.abs(grad_adj - grad_fd)))
print(f"GRAPE adjoint vs finite-diff max error: {max_diff:.3e}")
assert max_diff < 1e-8, "Exact GRAPE adjoint gradient must match finite differences"
