import numpy as np


def _c_1q():
    fn = ns["pauli_shadow_1q"]
    Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    Z = np.array([[1, 0], [0, -1]], dtype=complex)
    sy0 = fn("Y", 0)
    sy1 = fn("Y", 1)
    # Tr(Y * sy0) = +3, Tr(Z * sy0) = 0, average of |0> outcomes in X/Y/Z on |0>
    sx0 = fn("X", 0)
    sx1 = fn("X", 1)
    sz0 = fn("Z", 0)
    # On |0>: P(Z=0)=1, P(X=0)=P(X=1)=0.5, P(Y=0)=P(Y=1)=0.5 -> average shadow = |0><0|
    avg = (1.0 / 3.0) * (sz0 + 0.5 * (sx0 + sx1) + 0.5 * (sy0 + sy1))
    ok = (
        abs(float(np.real(np.trace(Y @ sy0))) - 3.0) < 1e-7
        and abs(float(np.real(np.trace(Z @ sy0)))) < 1e-7
        and bool(np.allclose(avg, np.array([[1, 0], [0, 0]]), atol=1e-7))
    )
    return ok, "1Q Pauli shadow inversion exact"


def _c_exp_and_mom():
    snaps = [
        ("ZZI", [0, 0, 1]),
        ("ZZI", [1, 1, 0]),
        ("XXI", [0, 0, 0]),
        ("XYZ", [0, 1, 0]),
    ]
    # ZZI matches snaps 0 and 1 -> each gives 3*3*(+1) = 9, mean over 4 snaps = 18/4 = 4.5
    est = ns["shadow_pauli_expectation"](snaps, "ZZI")
    mom = ns["median_of_means"]([1.0, 1.0, 1.0, 1.0, 1.0, 1000.0, 1.0, 1.0, 1.0, 1.0], 5)
    ok = abs(est - 4.5) < 1e-7 and abs(mom - 1.0) < 1e-7
    return ok, f"est={est:.2f}, mom={mom:.2f}"


check("Inversión de sombra de 1 qubit", "1-qubit Pauli shadow inversion", _c_1q)
check("Estimador multi-qubit y Median-of-Means", "Multi-qubit expectation and Median-of-Means", _c_exp_and_mom)
