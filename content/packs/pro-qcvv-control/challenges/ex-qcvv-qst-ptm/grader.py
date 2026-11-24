import math
import numpy as np


def _c_qst():
    rho_lin = ns["reconstruct_1q_density"](0.0, 0.0, 1.2)
    rho_psd = ns["project_psd_density"](rho_lin)
    evals = np.linalg.eigvalsh(0.5 * (rho_psd + rho_psd.conj().T))
    ok = (
        bool(np.allclose(rho_lin, np.diag([1.1, -0.1])))
        and bool(np.all(evals >= -1e-9))
        and abs(float(np.real(np.trace(rho_psd))) - 1.0) < 1e-8
        and bool(np.allclose(rho_psd, np.diag([1.0, 0.0]), atol=1e-7))
    )
    return ok, f"evals={np.round(evals, 4).tolist()}"


def _c_ptm():
    gamma = 0.25
    k0 = np.array([[1.0, 0.0], [0.0, math.sqrt(1.0 - gamma)]], dtype=complex)
    k1 = np.array([[0.0, math.sqrt(gamma)], [0.0, 0.0]], dtype=complex)
    r = ns["pauli_transfer_matrix"]([k0, k1])
    sq = math.sqrt(1.0 - gamma)
    expected = np.array(
        [
            [1.0, 0.0, 0.0, 0.0],
            [0.0, sq, 0.0, 0.0],
            [0.0, 0.0, sq, 0.0],
            [gamma, 0.0, 0.0, 1.0 - gamma],
        ],
        dtype=float,
    )
    return r.shape == (4, 4) and bool(np.allclose(r, expected, atol=1e-7)), f"R[3,0]={r[3,0]:.3f}"


check("Inversión lineal y proyección física PSD", "Linear inversion and physical PSD projection", _c_qst)
check("PTM exacta para decaimiento de amplitud", "Exact PTM for amplitude damping channel", _c_ptm)
