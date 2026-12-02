def _c_err_and_dist():
    e7 = ns["surface_code_logical_err"](7, 0.001, 0.01)  # 0.1 * 10^-4 = 1e-5
    d_req = ns["min_distance_for_budget"](0.001, 5e11, 0.01, 0.01)
    # target/ops = 2e-14 -> d=23 gives 1e-13 > 2e-14; d=25 gives 1e-14 <= 2e-14 -> d = 25
    ok = abs(e7 - 1e-5) < 1e-10 and d_req == 25
    return ok, f"e7={e7:.1e}, d_req={d_req}"


def _c_patch_and_distill():
    q25 = ns["surface_code_patch_qubits"](25)
    p_out = ns["distillation_15_to_1_err"](1e-3)
    ok = q25 == 1250 and abs(p_out - 3.5e-8) < 1e-12
    return ok, f"q25={q25}, p_out={p_out:.2e}"


check("Error lógico Surface Code y distancia impar mínima", "Surface Code logical error and minimum odd distance", _c_err_and_dist)
check("Huella física de parche y destilación 15-a-1", "Patch qubit count and 15-to-1 distillation error", _c_patch_and_distill)
