import math
import numpy as np


def _c_entropy_and_mi():
    bell = np.array([1, 0, 0, 1], dtype=complex) / math.sqrt(2.0)
    rho_bell = np.outer(bell, bell.conj())
    rho_class = 0.5 * np.diag([1.0, 0.0, 0.0, 1.0]).astype(complex)
    s_bell = ns["von_neumann_entropy"](rho_bell)
    mi_bell = ns["mutual_information_2q"](rho_bell)
    mi_class = ns["mutual_information_2q"](rho_class)
    ok = abs(s_bell) < 1e-8 and abs(mi_bell - 2.0) < 1e-7 and abs(mi_class - 1.0) < 1e-7
    return ok, f"mi_bell={mi_bell:.4f}, mi_class={mi_class:.4f}"


def _c_holevo():
    rho0 = np.array([[1.0, 0.0], [0.0, 0.0]], dtype=complex)
    ket_p = np.array([1.0, 1.0], dtype=complex) / math.sqrt(2.0)
    rho_p = np.outer(ket_p, ket_p.conj())
    chi_non_orth = ns["holevo_chi"]([0.5, 0.5], [rho0, rho_p])
    rho1 = np.array([[0.0, 0.0], [0.0, 1.0]], dtype=complex)
    chi_orth = ns["holevo_chi"]([0.5, 0.5], [rho0, rho1])
    ok = abs(chi_non_orth - 0.600876) < 1e-4 and abs(chi_orth - 1.0) < 1e-7
    return ok, f"chi_non_orth={chi_non_orth:.5f}, chi_orth={chi_orth:.5f}"


check("Entropía e información mutua (Bell vs clásico)", "Entropy and mutual information (Bell vs classical)", _c_entropy_and_mi)
check("Cota de Holevo ortogonal vs no ortogonal", "Holevo bound for orthogonal vs non-orthogonal states", _c_holevo)
