"""Declarative migration rules for legacy Qiskit (<1.0) -> modern Qiskit (2.x).

Sources:
  * https://quantum.cloud.ibm.com/docs/guides/qiskit-1.0-features
  * https://quantum.cloud.ibm.com/docs/guides/qiskit-2.0
Every "removed" entry below was verified empirically against Qiskit 2.5.2.
"""

from __future__ import annotations

from dataclasses import dataclass

# --------------------------------------------------------------------------------------
# Import-level actions
# --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Keep:
    pass


@dataclass(frozen=True)
class Move:
    """Import `name` from `module` instead (optionally renamed). Local alias is preserved."""

    module: str
    name: str
    note: str = ""
    requires: str = ""  # pip package that must be installed for the new import


@dataclass(frozen=True)
class Drop:
    """Remove the import. `manual=True` means user code relying on it needs human attention."""

    note: str
    manual: bool = False


@dataclass(frozen=True)
class Flag:
    """Keep the import untouched, but report it: there is no automatic replacement."""

    note: str


ImportAction = Keep | Move | Drop | Flag

GUIDE_1 = "https://quantum.cloud.ibm.com/docs/guides/qiskit-1.0-features"
GUIDE_2 = "https://quantum.cloud.ibm.com/docs/guides/qiskit-2.0"

# Whole-module prefix moves: legacy module prefix -> new module prefix.
MODULE_MOVES: dict[str, tuple[str, str]] = {
    # legacy prefix: (new prefix, pip requirement)
    "qiskit.providers.aer": ("qiskit_aer", "qiskit-aer"),
    "qiskit.tools.visualization": ("qiskit.visualization", ""),
    "qiskit.extensions": ("qiskit.circuit.library", ""),
    "qiskit.algorithms": ("qiskit_algorithms", "qiskit-algorithms"),
    "qiskit.providers.basicaer": ("qiskit.providers.basic_provider", ""),
    "qiskit.test.mock": ("qiskit_ibm_runtime.fake_provider", "qiskit-ibm-runtime"),
    "qiskit.visualization.qcstyle": ("qiskit.visualization.circuit.qcstyle", ""),
}

# Modules that were removed without an automatic replacement.
REMOVED_MODULES: dict[str, str] = {
    "qiskit.opflow": "qiskit.opflow was removed in Qiskit 1.0. Use qiskit.quantum_info "
    "(SparsePauliOp, Statevector, Operator) and the V2 primitives.",
    "qiskit.pulse": "qiskit.pulse was removed in Qiskit 2.0 without replacement "
    "(IBM QPUs no longer offer pulse access; see fractional gates).",
    "qiskit.scheduler": "qiskit.scheduler was removed in Qiskit 2.0 (pulse removal).",
    "qiskit.qobj": "qiskit.qobj was removed in Qiskit 2.0; pass circuits directly to backend.run().",
    "qiskit.providers.models": "qiskit.providers.models (BackendV1 configuration/properties) was "
    "removed in Qiskit 2.0; use backend.target.",
    "qiskit.qasm": "The legacy OpenQASM parser qiskit.qasm was removed; use qiskit.qasm2.",
    "qiskit.test": "qiskit.test is no longer public; there is no replacement.",
    "qiskit.providers.ibmq": "qiskit-ibmq-provider is retired; use qiskit-ibm-runtime "
    "(QiskitRuntimeService).",
    "qiskit.tools.events": "qiskit.tools.events was removed; use tqdm for progress bars.",
}

# Modules whose imports can simply be dropped (functionality gone, no code depends on names).
DROPPED_MODULES: dict[str, str] = {
    "qiskit.tools.jupyter": "qiskit.tools.jupyter (notebook magics) was removed in Qiskit 1.0.",
}

# Per-name rules: (module, name) -> action. Checked before module-prefix rules.
NAME_RULES: dict[tuple[str, str], ImportAction] = {
    ("qiskit", "Aer"): Move("qiskit_aer", "Aer", "qiskit.Aer moved to qiskit_aer.Aer (drop-in).",
                            "qiskit-aer"),
    ("qiskit", "BasicAer"): Move(
        "qiskit_aer", "Aer",
        "qiskit.BasicAer was removed; qiskit_aer.Aer provides the same simulator names "
        "(qasm_simulator, statevector_simulator, unitary_simulator).",
        "qiskit-aer",
    ),
    ("qiskit", "assemble"): Drop("assemble() was removed in Qiskit 2.0; calls were unwrapped "
                                 "and circuits are passed directly to backend.run()."),
    ("qiskit.compiler", "assemble"): Drop("assemble() was removed in Qiskit 2.0; calls were "
                                          "unwrapped."),
    ("qiskit", "IBMQ"): Drop("qiskit.IBMQ (qiskit-ibmq-provider) is retired. Use "
                             "qiskit_ibm_runtime.QiskitRuntimeService; IBMQ calls need manual "
                             "migration.", manual=True),
    ("qiskit", "__qiskit_version__"): Move("qiskit", "__version__",
                                           "__qiskit_version__ was removed; using __version__ "
                                           "(a string, not a dict)."),
    ("qiskit", "schedule"): Flag("qiskit.schedule was removed in Qiskit 2.0 (pulse removal)."),
    ("qiskit.compiler", "schedule"): Flag("schedule was removed in Qiskit 2.0 (pulse removal)."),
    ("qiskit.utils", "algorithm_globals"): Move("qiskit_algorithms.utils", "algorithm_globals",
                                                "algorithm_globals moved to qiskit_algorithms.",
                                                "qiskit-algorithms"),
    ("qiskit.utils", "QuantumInstance"): Flag("QuantumInstance was removed in Qiskit 1.0. "
                                              "Use the V2 primitives (Sampler/Estimator)."),
    ("qiskit.tools", "parallel_map"): Move("qiskit.utils", "parallel_map", ""),
    ("qiskit.tools.parallel", "parallel_map"): Move("qiskit.utils", "parallel_map", ""),
    ("qiskit.tools.monitor", "job_monitor"): Drop("job_monitor was removed; calls were replaced "
                                                  "by job.result(), which also blocks until the "
                                                  "job finishes."),
    ("qiskit.tools.monitor", "backend_monitor"): Drop("backend_monitor was removed (no "
                                                      "replacement).", manual=True),
    ("qiskit.tools.monitor", "backend_overview"): Drop("backend_overview was removed (no "
                                                       "replacement).", manual=True),
    ("qiskit.providers.ibmq", "least_busy"): Drop("least_busy moved to "
                                                  "QiskitRuntimeService.least_busy() in "
                                                  "qiskit-ibm-runtime.", manual=True),
    ("qiskit.extensions", "SingleQubitUnitary"): Move("qiskit.circuit.library", "UnitaryGate",
                                                      "SingleQubitUnitary -> UnitaryGate."),
    ("qiskit.extensions", "Snapshot"): Flag("Snapshot was removed; use qiskit-aer save "
                                            "instructions (e.g. qc.save_statevector())."),
    ("qiskit.extensions", "ExtensionError"): Move("qiskit.exceptions", "QiskitError",
                                                  "ExtensionError -> QiskitError."),
    ("qiskit.providers.basicaer", "BasicAerProvider"): Move("qiskit.providers.basic_provider",
                                                            "BasicProvider", ""),
    ("qiskit.providers.basicaer", "BasicAerJob"): Move("qiskit.providers.basic_provider",
                                                       "BasicProviderJob", ""),
    ("qiskit.providers.basicaer", "QasmSimulatorPy"): Move("qiskit.providers.basic_provider",
                                                           "BasicSimulator", ""),
    ("qiskit.providers.basicaer", "StatevectorSimulatorPy"): Flag(
        "StatevectorSimulatorPy was removed; use qiskit.quantum_info.Statevector(circuit)."),
    ("qiskit.providers.basicaer", "UnitarySimulatorPy"): Flag(
        "UnitarySimulatorPy was removed; use qiskit.quantum_info.Operator(circuit)."),
    ("qiskit.quantum_info.synthesis", "Quaternion"): Move("qiskit.quantum_info", "Quaternion", ""),
    ("qiskit.quantum_info.synthesis", "OneQubitEulerDecomposer"): Move(
        "qiskit.synthesis", "OneQubitEulerDecomposer", ""),
    ("qiskit.quantum_info.synthesis", "TwoQubitBasisDecomposer"): Move(
        "qiskit.synthesis", "TwoQubitBasisDecomposer", ""),
    ("qiskit.quantum_info.synthesis", "XXDecomposer"): Move("qiskit.synthesis", "XXDecomposer", ""),
    ("qiskit.quantum_info.synthesis", "two_qubit_cnot_decompose"): Move(
        "qiskit.synthesis", "two_qubit_cnot_decompose", ""),
    ("qiskit.transpiler.synthesis", "graysynth"): Move("qiskit.synthesis", "synth_cnot_phase_aam",
                                                       ""),
    ("qiskit.transpiler.synthesis", "cnot_synth"): Move("qiskit.synthesis",
                                                        "synth_cnot_count_full_pmh", ""),
}

# Removed V1 primitives: API differs (quasi_dists vs BitArray), so no blind rewrite.
for _p in ("Sampler", "Estimator", "BackendSampler", "BackendEstimator", "BaseSampler",
           "BaseEstimator"):
    NAME_RULES[("qiskit.primitives", _p)] = Flag(
        f"qiskit.primitives.{_p} (V1) was removed in Qiskit 2.0. Migrate to the V2 primitives "
        "(StatevectorSampler / StatevectorEstimator); the result format changed "
        "(quasi_dists -> data.<creg>.get_counts()).")

# Fake backends that stayed in Qiskit itself.
QISKIT_NATIVE_FAKES = {"GenericBackendV2"}

# --------------------------------------------------------------------------------------
# Attribute-chain rewrites (root alias of `qiskit` normalized to "qiskit")
# --------------------------------------------------------------------------------------

# normalized dotted name -> (replacement dotted name, needed `import X` or "")
ATTRIBUTE_REWRITES: dict[str, tuple[str, str]] = {
    "qiskit.Aer": ("qiskit_aer.Aer", "qiskit_aer"),
    "qiskit.BasicAer": ("qiskit_aer.Aer", "qiskit_aer"),
    "qiskit.__qiskit_version__": ("qiskit.__version__", ""),
    "qiskit.providers.aer": ("qiskit_aer", "qiskit_aer"),
    "qiskit.tools.visualization": ("qiskit.visualization", ""),
    "qiskit.extensions": ("qiskit.circuit.library", ""),
    "qiskit.algorithms": ("qiskit_algorithms", "qiskit_algorithms"),
    "qiskit.providers.basicaer": ("qiskit.providers.basic_provider", ""),
}

# --------------------------------------------------------------------------------------
# QuantumCircuit method rewrites
# --------------------------------------------------------------------------------------

# Pure renames with identical signatures (Qiskit 1.0 removals).
METHOD_RENAMES: dict[str, str] = {
    "cnot": "cx",
    "toffoli": "ccx",
    "fredkin": "cswap",
    "mct": "mcx",
    "bind_parameters": "assign_parameters",
    "u1": "p",
    "cu1": "cp",
    "mcu1": "mcp",
    "u3": "u",
}

# Methods removed without a safe automatic rewrite.
METHOD_MANUAL: dict[str, str] = {
    "snapshot": "QuantumCircuit.snapshot was removed; use qiskit-aer save instructions "
    "(e.g. qc.save_statevector()).",
    "isometry": "QuantumCircuit.isometry was removed; use qc.append(Isometry(...), qubits).",
    "iso": "QuantumCircuit.iso was removed; use qc.append(Isometry(...), qubits).",
    "uc": "QuantumCircuit.uc was removed; use qc.append(UCGate(...), [target, *controls]).",
    "ucrx": "QuantumCircuit.ucrx was removed; use qc.append(UCRXGate(...), [target, *controls]).",
    "ucry": "QuantumCircuit.ucry was removed; use qc.append(UCRYGate(...), [target, *controls]).",
    "ucrz": "QuantumCircuit.ucrz was removed; use qc.append(UCRZGate(...), [target, *controls]).",
    "add_calibration": "QuantumCircuit.add_calibration was removed in Qiskit 2.0 (pulse removal).",
}

# Methods whose names frequently collide with non-Qiskit APIs (e.g., numpy, custom classes).
# Only auto-rewritten when the receiver is identified as a QuantumCircuit; otherwise preserved
# and flagged for manual review (unless the receiver is a known non-circuit object).
AMBIGUOUS_AUTO_METHODS: set[str] = {"diagonal", "hamiltonian", "i", "squ"}

# QuantumCircuit methods that return a QuantumCircuit (used for receiver tracking).
CIRCUIT_RETURNING_METHODS: set[str] = {
    "copy", "decompose", "inverse", "compose", "reverse_bits",
    "remove_final_measurements", "power", "repeat", "control",
    "assign_parameters", "bind_parameters",
}

# QuantumCircuit classmethods that construct a QuantumCircuit.
CIRCUIT_CLASSMETHODS: set[str] = {"from_qasm_str", "from_qasm_file"}

# --------------------------------------------------------------------------------------
# execute() argument routing
# --------------------------------------------------------------------------------------

TRANSPILE_KWARGS = {
    "basis_gates", "coupling_map", "initial_layout", "seed_transpiler", "optimization_level",
    "scheduling_method", "layout_method", "routing_method", "translation_method",
    "approximation_degree", "unitary_synthesis_method", "target",
}
REMOVED_TRANSPILE_KWARGS = {
    "backend_properties": "backend_properties was removed in Qiskit 2.0; use target=.",
    "instruction_durations": "instruction_durations was removed in Qiskit 2.0; use target=.",
    "timing_constraints": "timing_constraints was removed in Qiskit 2.0; use target=.",
    "inst_map": "inst_map was removed in Qiskit 2.0 (pulse removal).",
    "schedule_circuit": "schedule_circuit/pulse scheduling was removed in Qiskit 2.0.",
}
# assemble() kwargs that map onto backend.run() options.
ASSEMBLE_RUN_KWARGS = {"shots", "memory", "seed_simulator", "parameter_binds", "init_qubits",
                       "rep_delay", "max_credits"}

# IPython line magics provided by the removed qiskit.tools.jupyter module.
QISKIT_MAGICS = ("qiskit_version_table", "qiskit_copyright", "qiskit_job_watcher",
                 "qiskit_disable_job_watcher", "qiskit_backend_overview", "qiskit_progress_bar")


def _matches(module: str, prefix: str) -> bool:
    return module == prefix or module.startswith(prefix + ".")


def resolve_from_import(module: str, name: str) -> ImportAction:
    """Decide what to do with `from <module> import <name>`."""
    if (module, name) in NAME_RULES:
        return NAME_RULES[(module, name)]

    for prefix, note in DROPPED_MODULES.items():
        if _matches(module, prefix):
            return Drop(note)

    if _matches(module, "qiskit.providers.fake_provider"):
        if name in QISKIT_NATIVE_FAKES:
            return Keep()
        if name.startswith("Fake"):
            return Move("qiskit_ibm_runtime.fake_provider", name,
                        "Fake backends moved to qiskit_ibm_runtime.fake_provider.",
                        "qiskit-ibm-runtime")
        return Keep()

    if _matches(module, "qiskit.quantum_info.synthesis"):
        return Flag("qiskit.quantum_info.synthesis was removed; most of it lives in "
                    "qiskit.synthesis now.")
    if _matches(module, "qiskit.transpiler.synthesis"):
        return Flag("qiskit.transpiler.synthesis was removed; see qiskit.synthesis.")
    if _matches(module, "qiskit.tools.monitor"):
        return Drop("qiskit.tools.monitor was removed (no replacement).", manual=True)

    for prefix, (new_prefix, requires) in MODULE_MOVES.items():
        if _matches(module, prefix):
            new_module = new_prefix + module[len(prefix):]
            return Move(new_module, name, f"{prefix} moved to {new_prefix}.", requires)

    for prefix, note in REMOVED_MODULES.items():
        if _matches(module, prefix):
            return Flag(note)

    if module == "qiskit.tools":
        return Flag("qiskit.tools was removed in Qiskit 1.0.")

    return Keep()


def resolve_module(module: str) -> ImportAction:
    """Decide what to do with `import <module>` (or the module part of a star import)."""
    for prefix, note in DROPPED_MODULES.items():
        if _matches(module, prefix):
            return Drop(note)
    for prefix, (new_prefix, requires) in MODULE_MOVES.items():
        if _matches(module, prefix):
            return Move(new_prefix + module[len(prefix):], "", f"{prefix} moved to {new_prefix}.",
                        requires)
    for prefix, note in REMOVED_MODULES.items():
        if _matches(module, prefix):
            return Flag(note)
    if _matches(module, "qiskit.tools") or _matches(module, "qiskit.quantum_info.synthesis") \
            or _matches(module, "qiskit.transpiler.synthesis"):
        return Flag(f"{module} was removed in Qiskit 1.0.")
    return Keep()
