import math

# 1. Ross-Selinger gridsynth scaling
eps4 = 1e-4
eps8 = 1e-8
eps12 = 1e-12
nt4 = 3.0 * math.log2(1.0 / eps4)
nt8 = 3.0 * math.log2(1.0 / eps8)
nt12 = 3.0 * math.log2(1.0 / eps12)
assert abs(nt12 / nt4 - 3.0) < 1e-9, "Expected 3x T-count growth from 1e-4 to 1e-12"

# 2. FeMoCo Surface Code QRE sizing (N_L=100, N_T=1e10, p_phys=1e-3, p_th=1e-2, eps_qec=0.01)
n_logical = 100
t_gates = 1e10
p_phys = 1e-3
p_th = 1e-2
eps_budget = 0.01
# Approximate 3 cycles per T-gate across algorithmic registers
spacetime_volume = 3.0 * t_gates * n_logical
per_op_budget = eps_budget / spacetime_volume

d = 3
while 0.1 * ((p_phys / p_th) ** ((d + 1) / 2.0)) > per_op_budget:
    d += 2

assert d == 27, f"Expected distance d=27, got {d}"
patch_phys = 2 * (d ** 2)
algo_phys = int(1.5 * n_logical * patch_phys)
assert patch_phys == 1458 and algo_phys == 218700

# 3. 15-to-1 magic state distillation vs qLDPC Gross Code [[144, 12, 12]]
p_out_lvl1 = 35.0 * (p_phys ** 3)
p_out_lvl2 = 35.0 * (p_out_lvl1 ** 3)
assert abs(p_out_lvl1 - 3.5e-8) < 1e-12
assert p_out_lvl2 < 1e-20

gross_phys_per_logical = (2 * 144) / 12.0  # 24 physical qubits per logical (data + check)
surface_to_gross_ratio = patch_phys / gross_phys_per_logical
assert abs(surface_to_gross_ratio - 60.75) < 1e-9

# 4. Wall-clock clock-speed multiplier (1 us vs 1 ms)
t_fast_sec = t_gates * d * 1e-6
t_slow_sec = t_gates * d * 1e-3
assert abs(t_slow_sec / t_fast_sec - 1000.0) < 1e-9

print(f"Ross-Selinger NT: eps=1e-4 -> {nt4:.2f}, eps=1e-8 -> {nt8:.2f}, eps=1e-12 -> {nt12:.2f}")
print(f"Surface Code FeMoCo: d={d}, patch={patch_phys}, algo_phys={algo_phys:,}")
print(f"15-to-1 distillation: L1={p_out_lvl1:.3e}, L2={p_out_lvl2:.3e}")
print(f"Gross Code [[144,12,12]]: {gross_phys_per_logical:.1f} phys/logical ({surface_to_gross_ratio:.2f}x denser than d={d} patch)")
print(f"Wall-clock (1e10 seq ops): 1us={t_fast_sec/3600.0:.2f} h vs 1ms={t_slow_sec/3600.0:.2f} h")
