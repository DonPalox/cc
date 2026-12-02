import math
import numpy as np


def _c_mps_ghz():
    ghz = np.zeros(16, dtype=complex)
    ghz[0] = 1.0 / math.sqrt(2.0)
    ghz[-1] = 1.0 / math.sqrt(2.0)
    mps = ns["statevector_to_mps"](ghz, 4, max_bond=2)
    rec = ns["mps_to_statevector"](mps)
    fid = float(abs(np.vdot(ghz, rec)) ** 2)
    ent = ns["middle_cut_entropy"](ghz, 4)
    shapes_ok = len(mps) == 4 and mps[0].shape[0] == 1 and mps[-1].shape[2] == 1 and max(t.shape[2] for t in mps) <= 2
    return shapes_ok and fid > 0.999999 and abs(ent - 1.0) < 1e-7, f"fid={fid:.6f}, S={ent:.4f}"


def _c_trunc_product():
    prod = np.ones(16, dtype=complex) / 4.0  # |++++>
    mps1 = ns["statevector_to_mps"](prod, 4, max_bond=1)
    rec1 = ns["mps_to_statevector"](mps1)
    fid1 = float(abs(np.vdot(prod, rec1)) ** 2)
    ent0 = ns["middle_cut_entropy"](prod, 4)
    return fid1 > 0.999999 and abs(ent0) < 1e-8 and mps1[1].shape == (1, 2, 1), f"fid1={fid1:.5f}, S={ent0:.4f}"


check("Compresión MPS exacta para GHZ-4 (χ=2) y entropía=1 bit", "Exact GHZ-4 MPS compression (chi=2) and 1-bit entropy", _c_mps_ghz)
check("Rango χ=1 y entropía 0 bits para estado producto", "Rank chi=1 and 0-bit entropy for product state", _c_trunc_product)
