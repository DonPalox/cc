"""Deterministic Stage-1 taxonomy classifier and bilingual summary builder ($0, offline-safe)."""

from __future__ import annotations

import re
from typing import Any

SPEC_LABELS_ES: dict[str, str] = {
    "spec-algorithms": "Algoritmos y Complejidad",
    "spec-hardware": "Hardware y Física Experimental",
    "spec-qec": "Corrección de Errores (QEC) y FTQC",
    "spec-software": "Software, Compilación y Mitigación",
    "spec-chemistry": "Simulación, Química y Materiales",
    "spec-crypto": "Criptografía Cuántica y PQC",
    "spec-qml": "Quantum Machine Learning y Optimización",
    "spec-qcvv": "Control Cuántico, Pulsos y Benchmarking (QCVV)",
    "spec-qit-tn": "Información Cuántica, Classical Shadows y Tensor Networks",
    "spec-ftqc-eng": "Ingeniería FTQC: QRE, Aritmética, CUDA-Q/QIR y Finanzas",
}

TAXONOMY_RULES: list[tuple[str, list[str], list[str]]] = [
    (
        "spec-qec",
        [
            "qec",
            "error correction",
            "surface code",
            "qldpc",
            "ldpc",
            "stabilizer",
            "fault-tolerant",
            "fault tolerant",
            "ftqc",
            "magic state",
            "lattice surgery",
            "decoder",
            "decoding",
            "mwpm",
            "bosonic",
            "gkp",
            "cat qubit",
            "syndrome",
            "stim",
            "logical qubit",
            "below threshold",
        ],
        ["qec-stabilizers-basics", "qec-surface-threshold", "qec-qldpc-frontier"],
    ),
    (
        "spec-hardware",
        [
            "superconducting",
            "transmon",
            "fluxonium",
            "josephson",
            "trapped ion",
            "trapped-ion",
            "qccd",
            "neutral atom",
            "rydberg",
            "tweezer",
            "photonic",
            "silicon spin",
            "quantum dot",
            "majorana",
            "topological qubit",
            "cryogenic",
            "willow",
            "heron",
            "helios",
            "quera",
            "quantinuum",
            "two-qubit gate fidelity",
        ],
        ["hw-superconducting", "hw-ions-atoms-frontier"],
    ),
    (
        "spec-algorithms",
        [
            "qsvt",
            "quantum signal processing",
            "qsp",
            "shor",
            "grover",
            "amplitude amplification",
            "phase estimation",
            "qpe",
            "qft",
            "fourier",
            "bqp",
            "qma",
            "query complexity",
            "block-encoding",
            "block encoding",
            "hhl",
            "quantum walk",
            "advantage",
        ],
        ["algo-oracles-qft-shor", "algo-grover-amplitude", "algo-qsvt-frontier"],
    ),
    (
        "spec-software",
        [
            "qiskit",
            "cirq",
            "pennylane",
            "openqasm",
            "transpile",
            "transpiler",
            "transpilation",
            "compile",
            "compiler",
            "compilation",
            "routing",
            "sabre",
            "clifford+t",
            "error mitigation",
            "zne",
            "probabilistic error cancellation",
            "pec",
            "twirling",
            "qir",
            "hpc",
            "release",
            "sdk",
        ],
        ["prog-qiskit2-primitives", "sw-compilation-routing", "sw-mitigation-hpc"],
    ),
    (
        "spec-chemistry",
        [
            "chemistry",
            "fermion",
            "jordan-wigner",
            "bravyi-kitaev",
            "hamiltonian simulation",
            "trotter",
            "qubitization",
            "lcu",
            "vqe",
            "sqd",
            "electronic structure",
            "molecule",
            "molecular",
            "hubbard",
            "spin chain",
            "many-body",
            "condensed matter",
        ],
        ["chem-fermion-mappings", "chem-trotter-qubitization", "chem-vqe-sqd"],
    ),
    (
        "spec-crypto",
        [
            "post-quantum",
            "pqc",
            "ml-kem",
            "ml-dsa",
            "slh-dsa",
            "kyber",
            "dilithium",
            "hqc",
            "nist",
            "qkd",
            "bb84",
            "key distribution",
            "cryptography",
            "cryptographic",
            "quantum internet",
            "quantum repeater",
            "entanglement swapping",
            "quantum network",
        ],
        ["crypto-threat-qkd", "crypto-nist-pqc-networks"],
    ),
    (
        "spec-qml",
        [
            "quantum machine learning",
            "qml",
            "barren plateau",
            "parameterized quantum circuit",
            "variational quantum",
            "quantum kernel",
            "parameter-shift",
            "qaoa",
            "maxcut",
            "qubo",
            "quantum annealing",
            "adiabatic",
            "ansatz",
            "neural network",
        ],
        ["qml-pqc-kernels-shift", "qml-barren-qaoa", "qml-annealing-adiabatic"],
    ),
    (
        "spec-qcvv",
        [
            "randomized benchmarking",
            "interleaved rb",
            "xeb",
            "cross-entropy benchmarking",
            "gate set tomography",
            "process tomography",
            "pauli transfer matrix",
            "pauli twirling",
            "randomized compiling",
            "drag pulse",
            "grape",
            "chopped random basis",
            "dcrab",
            "optimal control",
            "dynamical decoupling",
            "cpmg",
            "cross-resonance",
            "zz crosstalk",
            "eplg",
            "layer fidelity",
            "quantum volume",
            "clops",
            "qcvv",
            "leakage",
        ],
        ["qcvv-pulses-drag", "qcvv-rb-xeb-benchmarks", "qcvv-tomography-gst-pec"],
    ),
    (
        "spec-qit-tn",
        [
            "classical shadow",
            "classical shadows",
            "shadow tomography",
            "median-of-means",
            "tensor network",
            "matrix product state",
            "matrix product operator",
            "bond dimension",
            "peps",
            "dmrg",
            "tebd",
            "area law",
            "diamond norm",
            "choi matrix",
            "choi-jamiolkowski",
            "stinespring",
            "holevo",
            "helstrom",
            "von neumann entropy",
            "coherent information",
            "channel capacity",
        ],
        ["qit-classical-shadows", "qit-tensor-networks-mps", "qit-channels-diamond-helstrom"],
    ),
    (
        "spec-ftqc-eng",
        [
            "resource estimation",
            "qre",
            "t-count",
            "t-depth",
            "gridsynth",
            "ross-selinger",
            "magic state factory",
            "quantum adder",
            "gidney",
            "qrom",
            "qroam",
            "selectswap",
            "cuda-q",
            "cuquantum",
            "qir",
            "adaptive profile",
            "quantum fisher information",
            "heisenberg limit",
            "quantum metrology",
            "amplitude estimation",
            "qae",
            "option pricing",
        ],
        ["ftqc-qre-resource-estimation", "ftqc-arithmetic-qrom", "ftqc-cudaq-qir-hpc", "ftqc-metrology-finance"],
    ),
]

HIGH_IMPACT_KEYWORDS = [
    "threshold",
    "qldpc",
    "logical qubit",
    "fault-tolerant",
    "fault tolerant",
    "magic state",
    "qsvt",
    "nist",
    "fips",
    "barren plateau",
    "major release",
    "nature",
    "science",
    "qiskit",
    "stim",
    "sqd",
    "transversal",
    "classical shadow",
    "tensor network",
    "resource estimation",
    "cuda-q",
    "qir",
    "randomized compiling",
    "eplg",
]


_COMPILED_TAXONOMY_RULES: list[tuple[str, list[tuple[str, re.Pattern[str]]], list[str]]] = [
    (
        spec_id,
        [(kw, re.compile(r"\b" + re.escape(kw) + r"\b")) for kw in keywords],
        default_modules,
    )
    for spec_id, keywords, default_modules in TAXONOMY_RULES
]

_COMPILED_HIGH_IMPACT: list[tuple[str, re.Pattern[str]]] = [
    (kw, re.compile(r"\b" + re.escape(kw) + r"\b")) for kw in HIGH_IMPACT_KEYWORDS
]


def classify_radar_item(
    title: str,
    summary_en: str,
    source_type: str = "paper",
    existing_tags: list[str] | None = None,
) -> dict[str, Any]:
    """Deterministically classify a raw radar update into specializations, modules, and score."""
    haystack = f"{title} {summary_en} {' '.join(existing_tags or [])}".lower()

    matched_specs: list[str] = []
    matched_modules: list[str] = []
    matched_tags: list[str] = list(existing_tags or [])

    score = 52
    if source_type in {"milestone", "standard"}:
        score += 18
    elif source_type == "release":
        score += 14

    for spec_id, compiled_keywords, default_modules in _COMPILED_TAXONOMY_RULES:
        hits = [kw for kw, pattern in compiled_keywords if pattern.search(haystack)]
        if hits:
            matched_specs.append(spec_id)
            matched_modules.extend(default_modules[:2])
            for kw in hits[:3]:
                slug = kw.replace(" ", "-")
                if slug not in matched_tags:
                    matched_tags.append(slug)
            score += min(12, len(hits) * 4)

    if not matched_specs:
        matched_specs = ["spec-algorithms"]
        matched_modules = ["algo-qsvt-frontier"]

    for _boost_kw, boost_pattern in _COMPILED_HIGH_IMPACT:
        if boost_pattern.search(haystack):
            score += 4

    impact_score = max(40, min(99, score))
    spec_names_es = ", ".join(SPEC_LABELS_ES.get(s, s) for s in matched_specs[:3])
    clean_en = " ".join(summary_en.split())
    snippet = clean_en[:320] + ("..." if len(clean_en) > 320 else "")
    summary_es = f"[Áreas: {spec_names_es}] {snippet}"

    # Deduplicate preserving order
    dedup_specs = list(dict.fromkeys(matched_specs))
    dedup_mods = list(dict.fromkeys(matched_modules))
    dedup_tags = list(dict.fromkeys(matched_tags))[:8]

    return {
        "specialization_ids": dedup_specs,
        "module_ids": dedup_mods,
        "impact_score": impact_score,
        "tags": dedup_tags,
        "summary_es": summary_es,
        "summary_en": clean_en,
    }
