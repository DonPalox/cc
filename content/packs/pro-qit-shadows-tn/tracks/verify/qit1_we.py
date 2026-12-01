import math
import numpy as np


def vn_entropy(rho: np.ndarray) -> float:
    evals = np.linalg.eigvalsh(0.5 * (rho + rho.conj().T))
    evals = evals[evals > 1e-12]
    return float(-np.sum(evals * np.log2(evals)))


# 1) Bell state |Phi+>: S(AB)=0, S(A)=S(B)=1, S(A|B)=-1, I(A:B)=2
phi_plus = np.array([1.0, 0.0, 0.0, 1.0], dtype=complex) / math.sqrt(2.0)
rho_ab = np.outer(phi_plus, phi_plus.conj())
rho_a = np.trace(rho_ab.reshape(2, 2, 2, 2), axis1=1, axis2=3)
rho_b = np.trace(rho_ab.reshape(2, 2, 2, 2), axis1=0, axis2=2)

s_ab = vn_entropy(rho_ab)
s_a = vn_entropy(rho_a)
s_b = vn_entropy(rho_b)
s_a_given_b = s_ab - s_b
i_ab = s_a + s_b - s_ab
print(f"Bell S(AB)={s_ab:.3f}, S(A)={s_a:.3f}, S(A|B)={s_a_given_b:.3f}, I(A:B)={i_ab:.3f}")
assert abs(s_ab) < 1e-10 and abs(s_a - 1.0) < 1e-10
assert abs(s_a_given_b + 1.0) < 1e-10 and abs(i_ab - 2.0) < 1e-10

# 2) Holevo bound chi for equiprobable non-orthogonal {|0>, |+>}
ket0 = np.array([1.0, 0.0], dtype=complex)
ketp = np.array([1.0, 1.0], dtype=complex) / math.sqrt(2.0)
rho0 = np.outer(ket0, ket0.conj())
rho1 = np.outer(ketp, ketp.conj())
chi = vn_entropy(0.5 * (rho0 + rho1)) - 0.5 * (vn_entropy(rho0) + vn_entropy(rho1))
print(f"Holevo chi(|0>, |+>) = {chi:.6f} bits")
assert abs(chi - 0.600876) < 1e-5

# 3) Coherent information I_c(I/2, E_p) for erasure channel at p=0.2 vs p=0.5
# For rho = I/2, E_p(I/2) has eigenvalues [(1-p)/2, (1-p)/2, p] and E_p^c has [(p)/2, (p)/2, 1-p]
for p_er in (0.2, 0.5):
    eigs_out = np.array([(1.0 - p_er) / 2.0, (1.0 - p_er) / 2.0, p_er])
    eigs_env = np.array([p_er / 2.0, p_er / 2.0, 1.0 - p_er])
    s_out = float(-np.sum(eigs_out * np.log2(eigs_out)))
    s_env = float(-np.sum(eigs_env * np.log2(eigs_env)))
    ic = max(0.0, s_out - s_env)
    print(f"Erasure p={p_er}: Q={ic:.4f} (exact max(0, 1-2p)={max(0.0, 1.0 - 2.0 * p_er):.4f})")
    assert abs(ic - max(0.0, 1.0 - 2.0 * p_er)) < 1e-10
