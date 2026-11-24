import numpy as np


def piecewise_unitary(
    controls_x: list[float], controls_y: list[float], dt: float
) -> np.ndarray:
    # TODO: propagate U = U_{M-1} ... U_0 for H_m = 0.5*(ux*X + uy*Y)
    return np.eye(2, dtype=complex)


def unitary_process_fidelity(u_target: np.ndarray, u_actual: np.ndarray) -> float:
    # TODO: return |Tr(u_target^dag @ u_actual)|^2 / d^2
    return 0.0
