"""Tests for Qiskit 2.x + Aer circuit simulator, Linear Algebra Lab, and AST Sandbox."""

import math

import pytest

from app.quantum.landscapes import (
    QaoaPointRequest,
    VqeStepRequest,
    evaluate_qaoa_k3_point,
    get_qaoa_k3_landscape,
    get_vqe_h2_landscape,
    step_vqe_h2,
)
from app.quantum.linear_algebra import (
    LINEAR_ALGEBRA_PRESETS,
    LinearAlgebraRequest,
    analyze_linear_algebra,
)
from app.quantum.qec_stim import (
    StimSampleRequest,
    StimThresholdRequest,
    run_stim_decode_sample,
    run_stim_threshold_sweep,
)
from app.quantum.sandbox import SANDBOX_TEMPLATES, SandboxRequest, run_sandbox
from app.quantum.simulator import (
    CIRCUIT_PRESETS,
    NoiseConfig,
    SimulationRequest,
    simulate_circuit,
)


def test_bell_state_ideal_simulation() -> None:
    bell = CIRCUIT_PRESETS["bell"]
    res = simulate_circuit(
        SimulationRequest(num_qubits=bell["num_qubits"], gates=bell["gates"], shots=1024, seed=42)
    )
    assert set(res.ideal_counts.keys()) == {"00", "11"}
    assert abs(res.ideal_counts["00"] - 512) < 70
    assert abs(res.ideal_counts["11"] - 512) < 70

    amps = {a.bitstring: a for a in res.statevector}
    inv_sqrt2 = 1.0 / math.sqrt(2.0)
    assert amps["00"].re == pytest.approx(inv_sqrt2, abs=1e-4)
    assert amps["11"].re == pytest.approx(inv_sqrt2, abs=1e-4)
    assert amps["01"].prob == pytest.approx(0.0, abs=1e-6)
    assert amps["10"].prob == pytest.approx(0.0, abs=1e-6)

    for b in res.bloch_vectors:
        assert b.x == pytest.approx(0.0, abs=1e-4)
        assert b.y == pytest.approx(0.0, abs=1e-4)
        assert b.z == pytest.approx(0.0, abs=1e-4)
        assert b.entanglement_entropy_bits == pytest.approx(1.0, abs=1e-4)


def test_noisy_aer_simulation_and_t2_clamping() -> None:
    ghz = CIRCUIT_PRESETS["ghz3"]
    res = simulate_circuit(
        SimulationRequest(
            num_qubits=ghz["num_qubits"],
            gates=ghz["gates"],
            shots=2048,
            seed=99,
            noise=NoiseConfig(
                enabled=True,
                depolarizing_1q=0.01,
                depolarizing_2q=0.05,
                readout_error=0.04,
                t1_us=40.0,
                t2_us=250.0,  # Intentionally exceeds 2*T1 to verify safe clamping
            ),
        )
    )
    assert res.noisy_counts is not None
    assert res.noise_metrics is not None
    assert res.noise_metrics.effective_t2_us == pytest.approx(80.0, abs=1e-3)
    assert res.noise_metrics.classical_fidelity < 1.0
    assert res.noise_metrics.total_variation_distance > 0.0
    assert "OPENQASM 3" in res.openqasm3


def test_linear_algebra_hadamard_and_tensor_product() -> None:
    preset = LINEAR_ALGEBRA_PRESETS["hadamard_plus_one"]
    out = analyze_linear_algebra(
        LinearAlgebraRequest(
            v1=preset["v1"],
            v2=preset["v2"],
            matrix=preset["matrix"],
        )
    )
    ma = out["matrix_analysis"]
    assert ma is not None
    assert ma["is_unitary"] is True
    assert ma["is_hermitian"] is True
    evals = sorted(round(e["re"], 4) for e in ma["eigenvalues"])
    assert evals == [-1.0, 1.0]

    # |+> ⊗ |1> = [0, 1/sqrt2, 0, 1/sqrt2]
    tp = out["tensor_product"]
    inv_sqrt2 = 1.0 / math.sqrt(2.0)
    assert tp[0]["abs"] == pytest.approx(0.0, abs=1e-4)
    assert tp[1]["re"] == pytest.approx(inv_sqrt2, abs=1e-4)
    assert tp[2]["abs"] == pytest.approx(0.0, abs=1e-4)
    assert tp[3]["re"] == pytest.approx(inv_sqrt2, abs=1e-4)


def test_sandbox_executes_qiskit2_and_blocks_unsafe_code() -> None:
    ok_res = run_sandbox(SandboxRequest(code=SANDBOX_TEMPLATES["bell_aer"]["code"]))
    assert ok_res.success is True
    assert "Counts:" in ok_res.stdout
    assert ok_res.circuit_summary is not None
    assert ok_res.circuit_summary["num_qubits"] == 2

    blocked_import = run_sandbox(SandboxRequest(code="import os\nprint(os.listdir('.'))"))
    assert blocked_import.success is False
    assert "Disallowed import" in blocked_import.stderr

    blocked_open = run_sandbox(SandboxRequest(code="f = open('secret.txt', 'w')"))
    assert blocked_open.success is False
    assert "Disallowed builtin call" in blocked_open.stderr

    # Verify hardened AST blocks builtin aliasing, dunder introspection, and library file I/O
    for payload in (
        "f = open\nprint(f)",
        "imp = __import__\nprint(imp)",
        "ga = getattr\nprint(ga)",
        "import numpy as np\nnp.loadtxt('secret.txt')",
        "import numpy as np\nnp.load('secret.npy')",
        "import numpy as np\nnp.save('out.npy', [1])",
        "import stim\nstim.Circuit.from_file('secret.txt')",
        "from qiskit import QuantumCircuit\nQuantumCircuit.from_qasm_file('a.qasm')",
        "print('{0.__class__.__mro__}'.format(()))",
        "x = ().__class__.__bases__",
    ):
        res_blocked = run_sandbox(SandboxRequest(code=payload))
        assert res_blocked.success is False, f"Payload should have been blocked: {payload}"

    # Verify subprocess environment scrubbing strips secrets
    import os

    from app.quantum.sandbox import build_sanitized_subprocess_env

    os.environ["GEMINI_API_KEY"] = "top-secret-gemini-key"
    os.environ["SESSION_SECRET"] = "top-secret-hmac-key"
    try:
        clean_env = build_sanitized_subprocess_env()
        assert "GEMINI_API_KEY" not in clean_env
        assert "SESSION_SECRET" not in clean_env
    finally:
        os.environ.pop("GEMINI_API_KEY", None)
        os.environ.pop("SESSION_SECRET", None)


def test_density_matrix_ideal_vs_noisy_and_qubit_limit() -> None:
    bell = CIRCUIT_PRESETS["bell"]
    res = simulate_circuit(
        SimulationRequest(
            num_qubits=bell["num_qubits"],
            gates=bell["gates"],
            shots=512,
            seed=42,
            noise=NoiseConfig(
                enabled=True,
                depolarizing_1q=0.005,
                depolarizing_2q=0.04,
                readout_error=0.02,
                t1_us=60.0,
                t2_us=45.0,
            ),
        )
    )
    assert res.density_matrix_ideal is not None
    assert res.density_matrix_noisy is not None
    assert res.density_matrix_ideal.dim == 4
    assert res.density_matrix_noisy.dim == 4
    assert res.density_matrix_ideal.abs[0][3] == pytest.approx(0.5, abs=1e-4)
    assert res.density_matrix_noisy.abs[0][3] < 0.5
    assert res.noise_metrics is not None
    assert res.noise_metrics.quantum_state_fidelity is not None
    assert res.noise_metrics.quantum_state_fidelity < 1.0
    assert res.noise_metrics.noisy_purity is not None
    assert res.noise_metrics.noisy_purity < 1.0

    # 5-qubit circuits omit 32x32 density matrix payload
    qec = CIRCUIT_PRESETS["bit_flip_qec"]
    res5 = simulate_circuit(
        SimulationRequest(
            num_qubits=qec["num_qubits"],
            gates=qec["gates"],
            shots=256,
            seed=7,
            noise=NoiseConfig(enabled=True),
        )
    )
    assert res5.density_matrix_ideal is None
    assert res5.density_matrix_noisy is None


def test_variational_landscapes_vqe_and_qaoa() -> None:
    vqe = get_vqe_h2_landscape()
    assert vqe["exact_e0"] == pytest.approx(-1.857275, abs=1e-4)
    assert len(vqe["points"]) == 65

    theta = 1.5
    last = None
    for _ in range(12):
        last = step_vqe_h2(VqeStepRequest(theta=theta, lr=0.6))
        theta = last["next_theta"]
    assert last is not None
    assert last["within_chemical_accuracy"] is True
    assert last["error_mha"] < 1.6

    qaoa = get_qaoa_k3_landscape()
    assert qaoa["best_cut_prob"] > 0.99
    pt = evaluate_qaoa_k3_point(
        QaoaPointRequest(gamma=qaoa["best_gamma"], beta=qaoa["best_beta"])
    )
    assert pt["cut_probability"] > 0.99
    assert sum(p["prob"] for p in pt["probabilities"]) == pytest.approx(1.0, abs=1e-4)

    # Verify QAOA K3 preset includes all 3 triangle edges (0,1), (1,2), (0,2)
    qaoa_preset = CIRCUIT_PRESETS["qaoa_maxcut"]
    cx_pairs = [tuple(g["targets"]) for g in qaoa_preset["gates"] if g["name"] == "cx"]
    assert cx_pairs == [(0, 1), (0, 1), (1, 2), (1, 2), (0, 2), (0, 2)]


def test_stim_qec_threshold_sample_and_sandbox_charts() -> None:
    sweep = run_stim_threshold_sweep(
        StimThresholdRequest(
            distances=[3, 5],
            noise_rates=[0.003, 0.015],
            shots=800,
            seed=7,
        )
    )
    assert sweep["distances"] == [3, 5]
    assert len(sweep["curves"]) == 2
    by_d = {c["distance"]: {pt["p"]: pt["logical_error_rate"] for pt in c["points"]} for c in sweep["curves"]}
    # Below threshold d=5 beats d=3; above threshold d=5 is worse than d=3
    assert by_d[5][0.003] < by_d[3][0.003]
    assert by_d[5][0.015] > by_d[3][0.015]
    assert sweep["estimated_threshold"] is not None
    assert 0.003 <= sweep["estimated_threshold"] <= 0.015

    sample = run_stim_decode_sample(StimSampleRequest(distance=5, rounds=3, noise_rate=0.005, shots=200, seed=42))
    assert sample["num_qubits"] > 25
    assert sample["num_detectors"] > 0
    assert sample["num_dem_errors"] > 0
    assert len(sample["sample_traces"]) == 12
    assert "QUBIT_COORDS" in sample["stim_circuit_preview"]
    assert any(tok in sample["stim_circuit_preview"] for tok in ("TICK", "R ", "RX ", "CX "))

    sb_stim = run_sandbox(SandboxRequest(code=SANDBOX_TEMPLATES["stim_surface_decode"]["code"]))
    assert sb_stim.success is True
    assert sb_stim.chart_data is not None
    assert sb_stim.chart_data["kind"] == "bar"
    assert len(sb_stim.chart_data["items"]) == 2


def test_pro2_sandbox_templates_execute_with_charts() -> None:
    for tpl_id in (
        "rabi_drag_pulse",
        "rb_decay_fit",
        "classical_shadows_pauli",
        "mps_svd_truncation",
        "qre_ftqc_estimator",
        "qae_finance_pricing",
    ):
        res = run_sandbox(SandboxRequest(code=SANDBOX_TEMPLATES[tpl_id]["code"]))
        assert res.success is True, f"Template {tpl_id} failed: {res.stderr}"
        assert res.chart_data is not None, f"Template {tpl_id} missing chart_data"
        assert res.chart_data["kind"] == "bar"
        assert len(res.chart_data["items"]) >= 2


def test_step_snapshots_and_new_circuit_presets_and_templates() -> None:
    for preset_id in ("visual_interference", "phase_kickback", "bernstein_vazirani", "bell_noisy"):
        preset = CIRCUIT_PRESETS[preset_id]
        res = simulate_circuit(
            SimulationRequest(
                num_qubits=preset["num_qubits"],
                gates=preset["gates"],
                shots=256,
                seed=42,
            )
        )
        expected_steps = sum(1 for g in preset["gates"] if g["name"] != "barrier") + 1
        assert len(res.step_snapshots) == expected_steps
        assert res.step_snapshots[0].step_index == 0

    for tpl_id in (
        "qiskit2_primitives_v2",
        "qsvt_1q_qsp",
        "qldpc_parity_check",
        "trotter_vs_exact",
        "transpile_sabre_routing",
        "pqc_parameter_shift",
        "choi_channel_diamond",
        "entropies_holevo",
    ):
        sb = run_sandbox(SandboxRequest(code=SANDBOX_TEMPLATES[tpl_id]["code"]))
        assert sb.success is True, f"Sandbox template {tpl_id} failed: {sb.stderr}"

