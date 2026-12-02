import math
import numpy as np

# 3-level transmon simulation comparing bare Gaussian (lam=0.0) vs DRAG (lam=0.5, 1.0)
T, steps = 8.0, 200
dt = T / steps
t = np.linspace(0.5 * dt, T - 0.5 * dt, steps)
alpha = -2.0 * math.pi * 0.28  # rad/ns (-280 MHz)
sigma = 1.8

raw_env = np.exp(-0.5 * ((t - T / 2.0) / sigma) ** 2)
edge = float(math.exp(-0.5 * ((0.0 - T / 2.0) / sigma) ** 2))
env = np.maximum(raw_env - edge, 0.0)
omega_i = env * (math.pi / float(np.sum(env) * dt))
d_omega_i = np.gradient(omega_i, dt)

s2 = math.sqrt(2.0)
H0 = np.diag([0.0, 0.0, alpha]).astype(complex)
HI = 0.5 * np.array([[0.0, 1.0, 0.0], [1.0, 0.0, s2], [0.0, s2, 0.0]], dtype=complex)
HQ = 0.5 * np.array(
    [[0.0, -1j, 0.0], [1j, 0.0, -1j * s2], [0.0, 1j * s2, 0.0]], dtype=complex
)

results = {}
for lam in (0.0, 0.5, 1.0):
    psi = np.array([1.0, 0.0, 0.0], dtype=complex)
    for oi, oq in zip(omega_i, -(lam / alpha) * d_omega_i):
        ev, vc = np.linalg.eigh(H0 + float(oi) * HI + float(oq) * HQ)
        psi = vc @ (np.exp(-1j * ev * dt) * (vc.conj().T @ psi))
    p1 = float(abs(psi[1]) ** 2)
    p2 = float(abs(psi[2]) ** 2)
    results[lam] = (p1, p2)
    print(f"lambda={lam:.1f}: P(|1>)={p1:.6f}, leakage P(|2>)={p2:.3e}")

assert results[0.0][1] > 3e-4, "Expected bare fast Gaussian to show substantial leakage"
assert results[0.5][1] < results[0.0][1] * 0.25, "Expected DRAG lam=0.5 to suppress leakage"
assert results[1.0][1] < 1e-5, "Expected DRAG lam=1.0 to suppress |2> leakage below 1e-5"
assert results[0.5][0] > 0.999, "Expected DRAG lam=0.5 high |1> population transfer"
