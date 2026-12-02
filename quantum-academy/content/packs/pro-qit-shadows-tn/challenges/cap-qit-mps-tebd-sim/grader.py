import math
import numpy as np


def _contract(mps):
    acc = np.array([[1.0]], dtype=complex)
    for t in mps:
        acc = np.tensordot(acc, t, axes=([-1], [0]))
    return acc.reshape(-1)


def _c_cnot_gate():
    t0 = np.array([[[1.0], [1.0]]], dtype=complex) / math.sqrt(2.0)  # |+>
    t1 = np.array([[[1.0], [0.0]]], dtype=complex)                    # |0>
    cnot = np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]], dtype=complex)
    bell_mps = ns["apply_2q_gate_mps"]([t0, t1], 0, cnot, max_bond=4)
    psi = _contract(bell_mps)
    bell_ref = np.array([1, 0, 0, 1], dtype=complex) / math.sqrt(2.0)
    fid = float(abs(np.vdot(bell_ref, psi)) ** 2)
    return fid > 0.999999, f"bell_fid={fid:.6f}"


def _c_tebd_exact():
    n, j_c, hx, dt, steps = 4, 1.0, 0.7, 0.08, 8
    mps = ns["tebd_ising_evolve"](n, j_c, hx, dt, steps, max_bond=8)
    psi_mps = _contract(mps)

    # Exact Trotter reference
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    I2 = np.eye(2, dtype=complex)
    u_x = math.cos(dt * hx) * I2 + 1j * math.sin(dt * hx) * X
    u_x_all = np.kron(np.kron(u_x, u_x), np.kron(u_x, u_x))
    ep = complex(math.cos(dt * j_c), math.sin(dt * j_c))
    em = complex(math.cos(dt * j_c), -math.sin(dt * j_c))
    u_zz = np.diag([ep, em, em, ep])
    u_even = np.kron(u_zz, u_zz)
    u_odd = np.kron(I2, np.kron(u_zz, I2))

    psi_ref = np.zeros(16, dtype=complex)
    psi_ref[0] = 1.0
    for _ in range(steps):
        psi_ref = u_odd @ (u_even @ (u_x_all @ psi_ref))

    fid = float(abs(np.vdot(psi_ref, psi_mps)) ** 2)
    zz0 = ns["mps_zz_expectation"](mps, 0)
    z0 = np.diag([1.0, -1.0])
    zz_op = np.kron(np.kron(z0, z0), np.eye(4))
    zz_ref = float(np.real(np.vdot(psi_ref, zz_op @ psi_ref)))
    return fid > 0.999999 and abs(zz0 - zz_ref) < 1e-6, f"fid={fid:.6f}, zz0={zz0:.4f}"


check("Aplicación de compuerta 2Q + SVD en MPS", "2Q gate application + SVD on MPS", _c_cnot_gate)
check("Evolución TEBD Ising 4Q vs vector exacto y ⟨Z₀Z₁⟩", "4Q Ising TEBD vs exact statevector and <Z0Z1>", _c_tebd_exact)
