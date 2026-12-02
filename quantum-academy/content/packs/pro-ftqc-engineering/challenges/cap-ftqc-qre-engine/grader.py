def _c_femoco_and_rsa():
    surf_fe = ns["estimate_surface_qre"](100, 1e10, 1e-3, 0.01, 1.0, 0.01)
    # per_op = 0.01 / 3e12 = 3.33e-15 -> 0.1 * 10^-(d+1)/2 <= 3.33e-15 -> (d+1)/2 >= 14 -> d = 27
    # algo = 150 * 1458 = 218700; factory (2 lvl) = 64 * 1458 = 93312; total = 312012
    # runtime = 1e10 * 27 * 1e-6 / 3600 = 75.0 h
    ok_fe = (
        surf_fe["distance"] == 27
        and surf_fe["algo_qubits"] == 218700
        and surf_fe["factory_qubits"] == 93312
        and surf_fe["total_qubits"] == 312012
        and abs(surf_fe["runtime_hours"] - 75.0) < 1e-6
    )

    # Small toy 1-level distillation case: t_gates=1e4 -> target_err/t_gates=1e-6 > 3.5e-8
    surf_small = ns["estimate_surface_qre"](10, 1e4, 1e-3, 0.01, 1.0, 0.01)
    # per_op = 0.01 / 3e5 = 3.33e-8 -> (d+1)/2 >= 7 -> d = 13 -> factory 16*2*169=5408
    ok_small = surf_small["distance"] == 13 and surf_small["factory_qubits"] == 16 * 2 * 169
    return ok_fe and ok_small, f"FeMoCo surf={surf_fe}"


def _c_qldpc():
    surf_rsa = ns["estimate_surface_qre"](4096, 3e9, 1e-3, 0.01, 1.0, 0.01)
    qldpc_rsa = ns["estimate_qldpc_qre"](4096, 3e9, int(surf_rsa["distance"]))
    # blocks = ceil(4096/12) = 342; algo = 342 * 576 = 196992; ratio > 20x
    ratio = surf_rsa["total_qubits"] / qldpc_rsa["total_qubits"]
    ok = qldpc_rsa["blocks"] == 342 and qldpc_rsa["algo_qubits"] == 196992 and ratio > 20.0
    return ok, f"RSA Surface={surf_rsa['total_qubits']:,}, qLDPC={qldpc_rsa['total_qubits']:,} ({ratio:.1f}x saving)"


check("Presupuesto Surface Code para FeMoCo y niveles de fábrica", "FeMoCo Surface Code sizing and distillation level selection", _c_femoco_and_rsa)
check("Compresión >20x con qLDPC Gross Code en RSA-2048", "qLDPC Gross Code >20x compression on RSA-2048", _c_qldpc)
