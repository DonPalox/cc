"""Real Qiskit 2.x + Qiskit Aer circuit simulator with ideal and noisy execution."""

from __future__ import annotations

import math
from typing import Any

import numpy as np
from pydantic import BaseModel, Field, model_validator
from qiskit import QuantumCircuit, qasm3, transpile
from qiskit.quantum_info import (
    DensityMatrix,
    Statevector,
    state_fidelity,
)
from qiskit_aer import AerSimulator
from qiskit_aer.noise import (
    NoiseModel,
    ReadoutError,
    depolarizing_error,
    thermal_relaxation_error,
)

SUPPORTED_GATES = {
    "h",
    "x",
    "y",
    "z",
    "s",
    "sdg",
    "t",
    "tdg",
    "rx",
    "ry",
    "rz",
    "p",
    "u",
    "cx",
    "cy",
    "cz",
    "swap",
    "ccx",
    "crx",
    "cry",
    "crz",
    "cp",
    "barrier",
    "measure",
}


class GateSpec(BaseModel):
    """Single quantum gate or instruction in a circuit."""

    name: str
    targets: list[int] = Field(min_length=1, max_length=8)
    params: list[float] = Field(default_factory=list, max_length=3)
    classical_bit: int | None = None


class NoiseConfig(BaseModel):
    """Realistic hardware noise parameters for Qiskit Aer."""

    enabled: bool = False
    depolarizing_1q: float = Field(default=0.002, ge=0.0, le=0.25)
    depolarizing_2q: float = Field(default=0.015, ge=0.0, le=0.4)
    readout_error: float = Field(default=0.02, ge=0.0, le=0.4)
    t1_us: float = Field(default=120.0, gt=1.0, le=5000.0)
    t2_us: float = Field(default=90.0, gt=1.0, le=5000.0)


class SimulationRequest(BaseModel):
    """Input payload for circuit simulation."""

    num_qubits: int = Field(ge=1, le=8)
    gates: list[GateSpec] = Field(default_factory=list, max_length=256)
    shots: int = Field(default=1024, ge=64, le=16384)
    seed: int | None = Field(default=42, ge=0, le=2_147_483_647)
    noise: NoiseConfig = Field(default_factory=NoiseConfig)

    @model_validator(mode="after")
    def validate_targets(self) -> SimulationRequest:
        for idx, g in enumerate(self.gates):
            g_name = g.name.lower()
            if g_name not in SUPPORTED_GATES:
                raise ValueError(f"Unsupported gate '{g.name}' at index {idx}")
            for p_val in g.params:
                if not math.isfinite(p_val):
                    raise ValueError(f"Non-finite gate parameter at index {idx}")
            for q in g.targets:
                if q < 0 or q >= self.num_qubits:
                    raise ValueError(
                        f"Target qubit {q} out of range [0, {self.num_qubits - 1}] at gate {idx}"
                    )
            if len(set(g.targets)) != len(g.targets):
                raise ValueError(f"Duplicate qubit indices in gate '{g.name}' at index {idx}")
        return self


class StateAmplitude(BaseModel):
    bitstring: str
    re: float
    im: float
    prob: float
    phase_rad: float


class BlochQubitState(BaseModel):
    qubit: int
    x: float
    y: float
    z: float
    purity: float
    entanglement_entropy_bits: float


class DensityMatrixData(BaseModel):
    dim: int
    labels: list[str]
    re: list[list[float]]
    im: list[list[float]]
    abs: list[list[float]]
    purity: float


class NoiseMetrics(BaseModel):
    classical_fidelity: float
    total_variation_distance: float
    effective_t2_us: float
    quantum_state_fidelity: float | None = None
    noisy_purity: float | None = None


class StepSnapshot(BaseModel):
    step_index: int
    gate_label: str
    gate_index: int | None = None
    targets: list[int] = Field(default_factory=list)
    statevector: list[StateAmplitude]
    bloch_vectors: list[BlochQubitState]


class SimulationResponse(BaseModel):
    num_qubits: int
    shots: int
    depth: int
    gate_counts: dict[str, int]
    two_qubit_gates: int
    ascii_diagram: str
    openqasm3: str
    statevector: list[StateAmplitude]
    bloch_vectors: list[BlochQubitState]
    step_snapshots: list[StepSnapshot] = Field(default_factory=list)
    ideal_counts: dict[str, int]
    noisy_counts: dict[str, int] | None = None
    noise_metrics: NoiseMetrics | None = None
    density_matrix_ideal: DensityMatrixData | None = None
    density_matrix_noisy: DensityMatrixData | None = None


def _apply_gate(qc: QuantumCircuit, gate: GateSpec) -> None:
    name = gate.name.lower()
    t = gate.targets
    p = gate.params

    def param(i: int, default: float = 0.0) -> float:
        return float(p[i]) if i < len(p) else default

    if name == "h":
        qc.h(t[0])
    elif name == "x":
        qc.x(t[0])
    elif name == "y":
        qc.y(t[0])
    elif name == "z":
        qc.z(t[0])
    elif name == "s":
        qc.s(t[0])
    elif name == "sdg":
        qc.sdg(t[0])
    elif name == "t":
        qc.t(t[0])
    elif name == "tdg":
        qc.tdg(t[0])
    elif name == "rx":
        qc.rx(param(0, math.pi / 2), t[0])
    elif name == "ry":
        qc.ry(param(0, math.pi / 2), t[0])
    elif name == "rz":
        qc.rz(param(0, math.pi / 2), t[0])
    elif name == "p":
        qc.p(param(0, math.pi / 4), t[0])
    elif name == "u":
        qc.u(param(0, math.pi / 2), param(1, 0.0), param(2, math.pi), t[0])
    elif name == "cx":
        if len(t) < 2:
            raise ValueError("cx requires 2 target qubits [control, target]")
        qc.cx(t[0], t[1])
    elif name == "cy":
        if len(t) < 2:
            raise ValueError("cy requires 2 target qubits")
        qc.cy(t[0], t[1])
    elif name == "cz":
        if len(t) < 2:
            raise ValueError("cz requires 2 target qubits")
        qc.cz(t[0], t[1])
    elif name == "swap":
        if len(t) < 2:
            raise ValueError("swap requires 2 target qubits")
        qc.swap(t[0], t[1])
    elif name == "ccx":
        if len(t) < 3:
            raise ValueError("ccx requires 3 target qubits [c1, c2, target]")
        qc.ccx(t[0], t[1], t[2])
    elif name == "crx":
        if len(t) < 2:
            raise ValueError("crx requires 2 target qubits")
        qc.crx(param(0, math.pi / 2), t[0], t[1])
    elif name == "cry":
        if len(t) < 2:
            raise ValueError("cry requires 2 target qubits")
        qc.cry(param(0, math.pi / 2), t[0], t[1])
    elif name == "crz":
        if len(t) < 2:
            raise ValueError("crz requires 2 target qubits")
        qc.crz(param(0, math.pi / 2), t[0], t[1])
    elif name == "cp":
        if len(t) < 2:
            raise ValueError("cp requires 2 target qubits")
        qc.cp(param(0, math.pi / 2), t[0], t[1])
    elif name == "barrier":
        qc.barrier(*t)
    elif name == "measure":
        cbit = gate.classical_bit if gate.classical_bit is not None else t[0]
        if cbit < 0 or cbit >= qc.num_clbits:
            cbit = t[0]
        qc.measure(t[0], cbit)


def _build_noise_model(noise: NoiseConfig) -> tuple[NoiseModel, float]:
    """Build a physically valid Qiskit Aer NoiseModel (clamping T2 <= 2*T1)."""
    model = NoiseModel()
    t1_ns = noise.t1_us * 1000.0
    effective_t2_us = min(noise.t2_us, 2.0 * noise.t1_us)
    t2_ns = effective_t2_us * 1000.0

    gate_1q_ns = 40.0
    gate_2q_ns = 250.0

    # Physical 1Q microwave pulse gates (virtual Z-frame rotations rz/p/z/s/t incur 0 duration/error)
    single_gates = ["sx", "x", "h", "y", "rx", "ry", "u"]
    two_gates = ["cx", "cy", "cz", "swap", "crx", "cry", "crz", "cp"]

    err_1q = depolarizing_error(noise.depolarizing_1q, 1).compose(
        thermal_relaxation_error(t1_ns, t2_ns, gate_1q_ns)
    )
    err_2q_therm = thermal_relaxation_error(t1_ns, t2_ns, gate_2q_ns).tensor(
        thermal_relaxation_error(t1_ns, t2_ns, gate_2q_ns)
    )
    err_2q = depolarizing_error(noise.depolarizing_2q, 2).compose(err_2q_therm)

    model.add_all_qubit_quantum_error(err_1q, single_gates)
    model.add_all_qubit_quantum_error(err_2q, two_gates)

    if noise.readout_error > 0.0:
        p = noise.readout_error
        ro = ReadoutError([[1.0 - p, p], [p, 1.0 - p]])
        model.add_all_qubit_readout_error(ro)

    return model, effective_t2_us


def _compute_distribution_metrics(
    ideal: dict[str, int], noisy: dict[str, int], shots: int
) -> tuple[float, float]:
    keys = set(ideal.keys()) | set(noisy.keys())
    fidelity_sqrt = 0.0
    tvd = 0.0
    for k in keys:
        p = ideal.get(k, 0) / shots
        q = noisy.get(k, 0) / shots
        fidelity_sqrt += math.sqrt(p * q)
        tvd += abs(p - q)
    classical_fidelity = min(1.0, max(0.0, fidelity_sqrt * fidelity_sqrt))
    return round(classical_fidelity, 4), round(0.5 * tvd, 4)


def _serialize_density_matrix(rho: DensityMatrix, num_qubits: int) -> DensityMatrixData:
    mat = np.asarray(rho.data, dtype=complex)
    dim = int(mat.shape[0])
    labels = [format(i, f"0{num_qubits}b") for i in range(dim)]
    re_mat = [[round(float(np.real(mat[r, c])), 5) for c in range(dim)] for r in range(dim)]
    im_mat = [[round(float(np.imag(mat[r, c])), 5) for c in range(dim)] for r in range(dim)]
    abs_mat = [[round(float(np.abs(mat[r, c])), 5) for c in range(dim)] for r in range(dim)]
    purity = float(np.real(np.trace(mat @ mat)))
    return DensityMatrixData(
        dim=dim,
        labels=labels,
        re=re_mat,
        im=im_mat,
        abs=abs_mat,
        purity=round(min(1.0, max(0.0, purity)), 5),
    )


_IDEAL_AER_SIM = AerSimulator()


def _serialize_statevector(sv: Statevector, num_qubits: int) -> list[StateAmplitude]:
    amplitudes: list[StateAmplitude] = []
    for idx, amp in enumerate(sv.data):
        bitstring = format(idx, f"0{num_qubits}b")
        re = float(np.real(amp))
        im = float(np.imag(amp))
        prob = float(re * re + im * im)
        phase = float(math.atan2(im, re)) if prob > 1e-12 else 0.0
        amplitudes.append(
            StateAmplitude(
                bitstring=bitstring,
                re=round(re, 6),
                im=round(im, 6),
                prob=round(prob, 6),
                phase_rad=round(phase, 6),
            )
        )
    return amplitudes


def _serialize_bloch_vectors(sv: Statevector, num_qubits: int) -> list[BlochQubitState]:
    psi_tensor = np.asarray(sv.data, dtype=complex).reshape((2,) * num_qubits)
    bloch_vectors: list[BlochQubitState] = []
    for q in range(num_qubits):
        psi_q = np.moveaxis(psi_tensor, num_qubits - 1 - q, 0).reshape(2, -1)
        rho = psi_q @ psi_q.conj().T
        r00 = float(np.real(rho[0, 0]))
        r11 = float(np.real(rho[1, 1]))
        r01 = rho[0, 1]
        bx = float(2.0 * np.real(r01))
        by = float(-2.0 * np.imag(r01))
        bz = r00 - r11
        purity = float(r00 * r00 + r11 * r11 + 2.0 * (np.real(r01) ** 2 + np.imag(r01) ** 2))
        if num_qubits > 1:
            r_len = min(1.0, math.sqrt(bx * bx + by * by + bz * bz))
            l1 = 0.5 * (1.0 + r_len)
            l2 = 0.5 * (1.0 - r_len)
            ent = 0.0
            if l1 > 1e-15:
                ent -= l1 * math.log2(l1)
            if l2 > 1e-15:
                ent -= l2 * math.log2(l2)
        else:
            ent = 0.0
        bloch_vectors.append(
            BlochQubitState(
                qubit=q,
                x=round(bx, 5),
                y=round(by, 5),
                z=round(bz, 5),
                purity=round(min(1.0, max(0.0, purity)), 5),
                entanglement_entropy_bits=round(max(0.0, ent), 5),
            )
        )
    return bloch_vectors


def _format_gate_label(gate: GateSpec) -> str:
    name = gate.name.upper()
    if name == "SDG":
        name = "S†"
    elif name == "TDG":
        name = "T†"
    t_str = ",".join(f"q{q}" for q in gate.targets)
    if gate.params:
        p_str = ",".join(f"{p:.2f}" for p in gate.params)
        return f"{name}({p_str}; {t_str})"
    return f"{name}({t_str})"


def simulate_circuit(req: SimulationRequest) -> SimulationResponse:
    """Execute circuit on Qiskit 2.x + AerSimulator and compute full diagnostics."""
    has_explicit_measure = any(g.name.lower() == "measure" for g in req.gates)

    qc_unitary = QuantumCircuit(req.num_qubits)
    qc_meas = QuantumCircuit(req.num_qubits, req.num_qubits)

    step_snapshots: list[StepSnapshot] = []
    collect_steps = req.num_qubits <= 6
    sv_cur = Statevector.from_label("0" * req.num_qubits) if collect_steps else None
    if collect_steps and sv_cur is not None:
        step_snapshots.append(
            StepSnapshot(
                step_index=0,
                gate_label=f"|{'0' * req.num_qubits}⟩",
                gate_index=None,
                targets=[],
                statevector=_serialize_statevector(sv_cur, req.num_qubits),
                bloch_vectors=_serialize_bloch_vectors(sv_cur, req.num_qubits),
            )
        )

    for idx, g in enumerate(req.gates):
        g_name = g.name.lower()
        if g_name != "measure":
            _apply_gate(qc_unitary, g)
            if collect_steps and sv_cur is not None and g_name != "barrier":
                qc_step = QuantumCircuit(req.num_qubits)
                _apply_gate(qc_step, g)
                sv_cur = sv_cur.evolve(qc_step)
                step_snapshots.append(
                    StepSnapshot(
                        step_index=len(step_snapshots),
                        gate_label=_format_gate_label(g),
                        gate_index=idx,
                        targets=list(g.targets),
                        statevector=_serialize_statevector(sv_cur, req.num_qubits),
                        bloch_vectors=_serialize_bloch_vectors(sv_cur, req.num_qubits),
                    )
                )
        _apply_gate(qc_meas, g)

    if not has_explicit_measure:
        qc_meas.measure(range(req.num_qubits), range(req.num_qubits))

    sv = sv_cur if sv_cur is not None else Statevector.from_instruction(qc_unitary)
    rho_ideal = DensityMatrix(sv) if req.num_qubits <= 4 else None
    dm_ideal = _serialize_density_matrix(rho_ideal, req.num_qubits) if rho_ideal is not None else None
    dm_noisy: DensityMatrixData | None = None

    amplitudes = _serialize_statevector(sv, req.num_qubits)
    bloch_vectors = _serialize_bloch_vectors(sv, req.num_qubits)

    ideal_job = _IDEAL_AER_SIM.run(qc_meas, shots=req.shots, seed_simulator=req.seed)
    ideal_counts_raw = ideal_job.result().get_counts()
    ideal_counts = {str(k): int(v) for k, v in sorted(ideal_counts_raw.items())}

    noisy_counts: dict[str, int] | None = None
    noise_metrics: NoiseMetrics | None = None
    if req.noise.enabled:
        noise_model, eff_t2 = _build_noise_model(req.noise)
        basis = ["id", "rz", "sx", "x", "cx", "measure", "reset"]
        noisy_sim = AerSimulator(noise_model=noise_model, basis_gates=basis)
        noisy_t = transpile(qc_meas, noisy_sim, optimization_level=1)
        noisy_job = noisy_sim.run(noisy_t, shots=req.shots, seed_simulator=req.seed)
        noisy_counts_raw = noisy_job.result().get_counts()
        noisy_counts = {str(k): int(v) for k, v in sorted(noisy_counts_raw.items())}
        fidelity, tvd = _compute_distribution_metrics(ideal_counts, noisy_counts, req.shots)

        q_state_fidelity: float | None = None
        noisy_purity: float | None = None
        if req.num_qubits <= 4 and rho_ideal is not None:
            dm_sim = AerSimulator(method="density_matrix", noise_model=noise_model)
            qc_dm_t = transpile(
                qc_unitary,
                basis_gates=["id", "rz", "sx", "x", "cx"],
                optimization_level=1,
            )
            qc_dm_t.save_density_matrix()
            dm_job = dm_sim.run(qc_dm_t, shots=1)
            rho_noisy = DensityMatrix(dm_job.result().data(0)["density_matrix"])
            dm_noisy = _serialize_density_matrix(rho_noisy, req.num_qubits)
            q_state_fidelity = round(
                min(1.0, max(0.0, float(state_fidelity(rho_ideal, rho_noisy)))),
                5,
            )
            noisy_purity = dm_noisy.purity

        noise_metrics = NoiseMetrics(
            classical_fidelity=fidelity,
            total_variation_distance=tvd,
            effective_t2_us=round(eff_t2, 2),
            quantum_state_fidelity=q_state_fidelity,
            noisy_purity=noisy_purity,
        )

    counts_dict = {str(k): int(v) for k, v in qc_meas.count_ops().items()}
    two_q_count = sum(
        v
        for k, v in counts_dict.items()
        if k in {"cx", "cy", "cz", "swap", "crx", "cry", "crz", "cp", "ccx"}
    )

    try:
        qasm_str = qasm3.dumps(qc_meas)
    except Exception:
        qasm_str = "// OpenQASM 3 export unavailable for current instruction set"

    return SimulationResponse(
        num_qubits=req.num_qubits,
        shots=req.shots,
        depth=int(qc_meas.depth()),
        gate_counts=counts_dict,
        two_qubit_gates=int(two_q_count),
        ascii_diagram=str(qc_meas.draw(output="text", fold=100)),
        openqasm3=qasm_str,
        statevector=amplitudes,
        bloch_vectors=bloch_vectors,
        step_snapshots=step_snapshots,
        ideal_counts=ideal_counts,
        noisy_counts=noisy_counts,
        noise_metrics=noise_metrics,
        density_matrix_ideal=dm_ideal,
        density_matrix_noisy=dm_noisy,
    )


CIRCUIT_PRESETS: dict[str, dict[str, Any]] = {
    "visual_interference": {
        "id": "visual_interference",
        "title": {"es": "Interferencia H → H vs. H → Z → H", "en": "Interference H → H vs. H → Z → H"},
        "description": {
            "es": "Dos Hadamard consecutivos cancelan el camino hacia |1⟩ por interferencia destructiva. Inserta una puerta Z en medio para invertir las fases a |1⟩.",
            "en": "Two consecutive Hadamards cancel the |1⟩ amplitude via destructive interference. Insert a Z gate in between to flip interference onto |1⟩.",
        },
        "num_qubits": 1,
        "gates": [
            {"name": "h", "targets": [0]},
            {"name": "h", "targets": [0]},
        ],
    },
    "phase_kickback": {
        "id": "phase_kickback",
        "title": {"es": "Retroceso de Fase (Phase Kickback)", "en": "Phase Kickback (|+⟩⊗|−⟩)"},
        "description": {
            "es": "Prepara q0=|0⟩→|+⟩ y ancilla q1=|1⟩→|−⟩; al aplicar CNOT(0,1), la fase −1 retrocede al qubit de control q0 y H(q0) lo revela como |1⟩.",
            "en": "Prepares control q0=|+⟩ and target q1=|−⟩; CNOT(0,1) kicks the −1 eigenvalue back onto q0, which final H(q0) reads out as |1⟩.",
        },
        "num_qubits": 2,
        "gates": [
            {"name": "x", "targets": [1]},
            {"name": "h", "targets": [0]},
            {"name": "h", "targets": [1]},
            {"name": "cx", "targets": [0, 1]},
            {"name": "h", "targets": [0]},
        ],
    },
    "bernstein_vazirani": {
        "id": "bernstein_vazirani",
        "title": {"es": "Bernstein–Vazirani (Secreto s=101)", "en": "Bernstein–Vazirani (Secret s=101)"},
        "description": {
            "es": "Descubre el secreto oculto s=101 (q2=1, q1=0, q0=1) en 1 sola consulta al oráculo mediante phase kickback en la ancilla q3=|−⟩.",
            "en": "Recovers the hidden bitstring s=101 (q2=1, q1=0, q0=1) in a single oracle query via phase kickback from ancilla q3=|−⟩.",
        },
        "num_qubits": 4,
        "gates": [
            {"name": "x", "targets": [3]},
            {"name": "h", "targets": [0]},
            {"name": "h", "targets": [1]},
            {"name": "h", "targets": [2]},
            {"name": "h", "targets": [3]},
            {"name": "barrier", "targets": [0, 1, 2, 3]},
            {"name": "cx", "targets": [0, 3]},
            {"name": "cx", "targets": [2, 3]},
            {"name": "barrier", "targets": [0, 1, 2, 3]},
            {"name": "h", "targets": [0]},
            {"name": "h", "targets": [1]},
            {"name": "h", "targets": [2]},
        ],
    },
    "bell_noisy": {
        "id": "bell_noisy",
        "title": {"es": "Par de Bell bajo Decoherencia T1/T2", "en": "Bell Pair under T1/T2 Decoherence"},
        "description": {
            "es": "Estado |Φ+⟩ diseñado para estudiar la caída de pureza Tr(ρ²) y la matriz de densidad bajo ruido físico T1/T2 y readout.",
            "en": "Bell state |Φ+⟩ paired with physical T1/T2 and readout noise to inspect purity decay Tr(ρ²) and density matrix coherences.",
        },
        "num_qubits": 2,
        "gates": [
            {"name": "h", "targets": [0]},
            {"name": "cx", "targets": [0, 1]},
        ],
    },
    "bell": {
        "id": "bell",
        "title": {"es": "Estado de Bell (|Φ+⟩)", "en": "Bell State (|Φ+⟩)"},
        "description": {
            "es": "Crea máximo entrelazamiento entre 2 qubits con H + CNOT: 50% |00⟩, 50% |11⟩ y entropía S=1 bit.",
            "en": "Creates maximal 2-qubit entanglement using H + CNOT: 50% |00⟩, 50% |11⟩ with S=1 bit entropy.",
        },
        "num_qubits": 2,
        "gates": [
            {"name": "h", "targets": [0]},
            {"name": "cx", "targets": [0, 1]},
        ],
    },
    "ghz3": {
        "id": "ghz3",
        "title": {"es": "Estado GHZ de 3 Qubits", "en": "3-Qubit GHZ State"},
        "description": {
            "es": "Estado multipartito (|000⟩+|111⟩)/√2 usado en metrología y pruebas de no-localidad.",
            "en": "Tripartite entangled state (|000⟩+|111⟩)/√2 used in quantum metrology and non-locality tests.",
        },
        "num_qubits": 3,
        "gates": [
            {"name": "h", "targets": [0]},
            {"name": "cx", "targets": [0, 1]},
            {"name": "cx", "targets": [0, 2]},
        ],
    },
    "teleportation": {
        "id": "teleportation",
        "title": {"es": "Teletransportación Cuántica (Estado |+i⟩)", "en": "Quantum Teleportation (|+i⟩ State)"},
        "description": {
            "es": "Prepara |+i⟩ en q0, comparte par de Bell (q1,q2) y reconstruye unitariamente el estado en q2.",
            "en": "Prepares |+i⟩ on q0, shares a Bell pair (q1,q2), and coherently reconstructs the state on q2.",
        },
        "num_qubits": 3,
        "gates": [
            {"name": "h", "targets": [0]},
            {"name": "s", "targets": [0]},
            {"name": "barrier", "targets": [0, 1, 2]},
            {"name": "h", "targets": [1]},
            {"name": "cx", "targets": [1, 2]},
            {"name": "barrier", "targets": [0, 1, 2]},
            {"name": "cx", "targets": [0, 1]},
            {"name": "h", "targets": [0]},
            {"name": "cx", "targets": [1, 2]},
            {"name": "cz", "targets": [0, 2]},
        ],
    },
    "deutsch_jozsa": {
        "id": "deutsch_jozsa",
        "title": {"es": "Deutsch–Jozsa (Oráculo Balanceado)", "en": "Deutsch–Jozsa (Balanced Oracle)"},
        "description": {
            "es": "Evalúa en una sola consulta si f(x) es constante o balanceada mediante retroceso de fase.",
            "en": "Determines in a single query whether f(x) is constant or balanced via phase kickback.",
        },
        "num_qubits": 3,
        "gates": [
            {"name": "x", "targets": [2]},
            {"name": "h", "targets": [0]},
            {"name": "h", "targets": [1]},
            {"name": "h", "targets": [2]},
            {"name": "barrier", "targets": [0, 1, 2]},
            {"name": "cx", "targets": [0, 2]},
            {"name": "cx", "targets": [1, 2]},
            {"name": "barrier", "targets": [0, 1, 2]},
            {"name": "h", "targets": [0]},
            {"name": "h", "targets": [1]},
        ],
    },
    "grover_2q": {
        "id": "grover_2q",
        "title": {"es": "Búsqueda de Grover (2 Qubits, objetivo |11⟩)", "en": "Grover Search (2 Qubits, target |11⟩)"},
        "description": {
            "es": "Una sola iteración de oráculo CZ + difusor amplifica |11⟩ al 100% de probabilidad.",
            "en": "A single CZ oracle + diffuser iteration amplifies target |11⟩ to 100% probability.",
        },
        "num_qubits": 2,
        "gates": [
            {"name": "h", "targets": [0]},
            {"name": "h", "targets": [1]},
            {"name": "cz", "targets": [0, 1]},
            {"name": "h", "targets": [0]},
            {"name": "h", "targets": [1]},
            {"name": "z", "targets": [0]},
            {"name": "z", "targets": [1]},
            {"name": "cz", "targets": [0, 1]},
            {"name": "h", "targets": [0]},
            {"name": "h", "targets": [1]},
        ],
    },
    "qft_3q": {
        "id": "qft_3q",
        "title": {"es": "Transformada Cuántica de Fourier (3 Qubits)", "en": "Quantum Fourier Transform (3 Qubits)"},
        "description": {
            "es": "Prepara |101⟩ y aplica QFT de 3 qubits con rotaciones de fase controlada y SWAP.",
            "en": "Prepares |101⟩ and applies a 3-qubit QFT using controlled-phase rotations and SWAP.",
        },
        "num_qubits": 3,
        "gates": [
            {"name": "x", "targets": [0]},
            {"name": "x", "targets": [2]},
            {"name": "barrier", "targets": [0, 1, 2]},
            {"name": "h", "targets": [2]},
            {"name": "cp", "targets": [1, 2], "params": [math.pi / 2]},
            {"name": "cp", "targets": [0, 2], "params": [math.pi / 4]},
            {"name": "h", "targets": [1]},
            {"name": "cp", "targets": [0, 1], "params": [math.pi / 2]},
            {"name": "h", "targets": [0]},
            {"name": "swap", "targets": [0, 2]},
        ],
    },
    "bit_flip_qec": {
        "id": "bit_flip_qec",
        "title": {"es": "Código QEC Bit-Flip [[3,1,1]] (d_X=3) con Error en q1", "en": "[[3,1,1]] Bit-Flip QEC Code (d_X=3) with Error on q1"},
        "description": {
            "es": "Codifica |+⟩ en 3 qubits físicos, inyecta un error X en q1, mide síndromes en ancillas q3,q4 y corrige con Toffoli.",
            "en": "Encodes |+⟩ into 3 physical qubits, injects an X error on q1, extracts syndromes onto q3,q4 and corrects.",
        },
        "num_qubits": 5,
        "gates": [
            {"name": "h", "targets": [0]},
            {"name": "cx", "targets": [0, 1]},
            {"name": "cx", "targets": [0, 2]},
            {"name": "barrier", "targets": [0, 1, 2, 3, 4]},
            {"name": "x", "targets": [1]},
            {"name": "barrier", "targets": [0, 1, 2, 3, 4]},
            {"name": "cx", "targets": [0, 3]},
            {"name": "cx", "targets": [1, 3]},
            {"name": "cx", "targets": [1, 4]},
            {"name": "cx", "targets": [2, 4]},
            {"name": "ccx", "targets": [3, 4, 1]},
        ],
    },
    "bb84": {
        "id": "bb84",
        "title": {"es": "Protocolo QKD BB84 (Interferencia de Eve)", "en": "BB84 QKD Protocol (Eve Eavesdropping)"},
        "description": {
            "es": "Alice envía bit 1 en base X (|−⟩); Eve intercepta en base Z perturbando el estado cuando Bob lee en X.",
            "en": "Alice sends bit 1 in X-basis (|−⟩); Eve intercepts in Z-basis, introducing measurable disturbance.",
        },
        "num_qubits": 2,
        "gates": [
            {"name": "x", "targets": [0]},
            {"name": "h", "targets": [0]},
            {"name": "cx", "targets": [0, 1]},
            {"name": "h", "targets": [0]},
        ],
    },
    "vqe_h2_ansatz": {
        "id": "vqe_h2_ansatz",
        "title": {"es": "Ansatz Variacional VQE para H₂ (2 Qubits)", "en": "VQE Variational Ansatz for H₂ (2 Qubits)"},
        "description": {
            "es": "Prepara estado Hartree-Fock |01⟩ y aplica excitación doble parametrizada con ángulo óptimo.",
            "en": "Prepares Hartree-Fock |01⟩ and applies a parameterized double-excitation ansatz.",
        },
        "num_qubits": 2,
        "gates": [
            {"name": "x", "targets": [0]},
            {"name": "ry", "targets": [1], "params": [0.223]},
            {"name": "cx", "targets": [1, 0]},
        ],
    },
    "qaoa_maxcut": {
        "id": "qaoa_maxcut",
        "title": {"es": "QAOA p=1 para MaxCut en Grafo Triángulo", "en": "QAOA p=1 for MaxCut on Triangle Graph"},
        "description": {
            "es": "Aplica operador de costo ZZ (γ) y mezclador X (β) en 3 qubits para encontrar cortes máximos.",
            "en": "Applies ZZ cost Hamiltonian (γ) and X mixer (β) across 3 qubits to sample maximum cuts.",
        },
        "num_qubits": 3,
        "gates": [
            {"name": "h", "targets": [0]},
            {"name": "h", "targets": [1]},
            {"name": "h", "targets": [2]},
            {"name": "cx", "targets": [0, 1]},
            {"name": "rz", "targets": [1], "params": [2.7489]},
            {"name": "cx", "targets": [0, 1]},
            {"name": "cx", "targets": [1, 2]},
            {"name": "rz", "targets": [2], "params": [2.7489]},
            {"name": "cx", "targets": [1, 2]},
            {"name": "cx", "targets": [0, 2]},
            {"name": "rz", "targets": [2], "params": [2.7489]},
            {"name": "cx", "targets": [0, 2]},
            {"name": "rx", "targets": [0], "params": [0.7854]},
            {"name": "rx", "targets": [1], "params": [0.7854]},
            {"name": "rx", "targets": [2], "params": [0.7854]},
        ],
    },
}
