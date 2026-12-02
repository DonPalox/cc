import math
import numpy as np


def _c_bell_plus_zero():
    # State |Phi+>_{0,1} x |0>_2 -> indices |000>=0, |110>=6
    psi = np.zeros(8, dtype=complex)
    psi[0] = 1.0 / math.sqrt(2.0)
    psi[6] = 1.0 / math.sqrt(2.0)
    snaps = ns["sample_pauli_shadows"](psi, 3, 2000, seed=19)
    preds = ns["predict_pauli_observables_mom"](
        snaps, ["XXI", "YYI", "ZZI", "IIZ", "ZII"], num_groups=10
    )
    ok = (
        abs(preds["XXI"] - 1.0) < 0.25
        and abs(preds["YYI"] + 1.0) < 0.25
        and abs(preds["ZZI"] - 1.0) < 0.25
        and abs(preds["IIZ"] - 1.0) < 0.15
        and abs(preds["ZII"]) < 0.15
    )
    return ok, f"preds={ {k: round(v, 3) for k, v in preds.items()} }"


def _c_purity():
    # Bell pair (0,1) x |+>_2 -> reduced(0,1) is pure (purity=1.0), reduced(0,2) is maximally mixed on q0 x pure on q2 (purity=0.5)
    psi = np.zeros(8, dtype=complex)
    psi[0] = 0.5  # |000>
    psi[1] = 0.5  # |001>
    psi[6] = 0.5  # |110>
    psi[7] = 0.5  # |111>
    snaps = ns["sample_pauli_shadows"](psi, 3, 2500, seed=31)
    pur_01 = ns["estimate_2q_purity_ustat"](snaps, (0, 1))
    pur_02 = ns["estimate_2q_purity_ustat"](snaps, (0, 2))
    ok = abs(pur_01 - 1.0) < 0.25 and abs(pur_02 - 0.5) < 0.20 and pur_01 > pur_02 + 0.25
    return ok, f"pur(0,1)={pur_01:.3f}, pur(0,2)={pur_02:.3f}"


check("Predicción Median-of-Means de Pauli sobre |Φ+⟩⊗|0⟩", "MoM Pauli shadow prediction on |Phi+>x|0>", _c_bell_plus_zero)
check("Pureza de subsistema con U-estadística (1.0 vs 0.5)", "U-statistic subsystem purity (1.0 vs 0.5)", _c_purity)
