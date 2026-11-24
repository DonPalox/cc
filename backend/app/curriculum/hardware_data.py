"""Structured comparative benchmark dataset of all 6 quantum hardware modalities."""

from __future__ import annotations

from typing import Any

HARDWARE_PLATFORMS: list[dict[str, Any]] = [
    {
        "id": "superconducting",
        "name": {"es": "Qubits Superconductores (Transmon / Fluxonium)", "en": "Superconducting Qubits (Transmon / Fluxonium)"},
        "physical_qubit": {"es": "Unión Josephson en resonador LC anharmónico (~4-6 GHz)", "en": "Josephson junction in anharmonic LC resonator (~4-6 GHz)"},
        "t1_t2": {"es": "100 – 400 µs (Transmon) / >1 ms (Fluxonium)", "en": "100 – 400 µs (Transmon) / >1 ms (Fluxonium)"},
        "fidelity_1q": "99.95% – 99.99%",
        "fidelity_2q": "99.5% – 99.9%",
        "gate_speed": {"es": "20 – 60 ns (1Q) / 40 – 300 ns (2Q)", "en": "20 – 60 ns (1Q) / 40 – 300 ns (2Q)"},
        "connectivity": {"es": "Plana local (heavy-hex o rejilla 2D)", "en": "Local planar (heavy-hex or 2D grid)"},
        "temperature": "~15 mK (criostato de dilución)",
        "leaders": "Google (Willow), IBM (Heron/Nighthawk), Rigetti, IQM",
        "strengths": {
            "es": "Puertas ultrarrápidas (nanosegundos), fabricación litográfica escalable, soporte maduro de Surface Code y qLDPC con acopladores sintonizables.",
            "en": "Nanosecond gate speeds, lithographic scalability, mature Surface Code & qLDPC support via tunable couplers.",
        },
        "bottlenecks": {
            "es": "Cableado criogénico de microondas, diafonía (crosstalk) y defectos de dos niveles (TLS).",
            "en": "Cryogenic microwave wiring density, crosstalk, and two-level system (TLS) surface defects.",
        },
    },
    {
        "id": "trapped_ions",
        "name": {"es": "Iones Atrapados (Arquitectura QCCD)", "en": "Trapped Ions (QCCD Architecture)"},
        "physical_qubit": {"es": "Estados hiperfinos/ópticos de iones (Yb⁺, Ba⁺, Ca⁺) en trampas RF", "en": "Hyperfine/optical states of ions (Yb⁺, Ba⁺, Ca⁺) in RF traps"},
        "t1_t2": {"es": "Segundos a minutos (coherencia excepcional)", "en": "Seconds to minutes (exceptional coherence)"},
        "fidelity_1q": "> 99.99%",
        "fidelity_2q": "99.8% – 99.95%",
        "gate_speed": {"es": "1 – 10 µs (1Q) / 20 – 200 µs (2Q + transporte)", "en": "1 – 10 µs (1Q) / 20 – 200 µs (2Q + shuttling)"},
        "connectivity": {"es": "Todo-con-todo (all-to-all) vía transporte QCCD", "en": "All-to-all via QCCD ion shuttling"},
        "temperature": "4 – 300 K (en cámara de ultra alto vacío)",
        "leaders": "Quantinuum (H-Series / Helios), IonQ, Oxford Ionics",
        "strengths": {
            "es": "Fidelidad líder en 2 qubits, qubits atómicos idénticos sin variación de fabricación, conectividad total ideal para códigos qLDPC.",
            "en": "Industry-leading 2Q gate fidelities, identical atomic qubits, all-to-all connectivity ideal for qLDPC codes.",
        },
        "bottlenecks": {
            "es": "Puertas 1000× más lentas que superconductores y complejidad óptica al escalar miles de láseres.",
            "en": "Gate times ~1000× slower than superconducting circuits and optical addressing complexity at large scale.",
        },
    },
    {
        "id": "neutral_atoms",
        "name": {"es": "Átomos Neutros (Pinzas Ópticas y Rydberg)", "en": "Neutral Atoms (Optical Tweezers & Rydberg)"},
        "physical_qubit": {"es": "Estados hiperfinos de Rb / Cs / Yb movidos con pinzas láser", "en": "Hyperfine states of Rb / Cs / Yb shuttled in optical tweezers"},
        "t1_t2": {"es": "1 – 10 s", "en": "1 – 10 s"},
        "fidelity_1q": "99.9% – 99.98%",
        "fidelity_2q": "99.5% – 99.7% (bloqueo Rydberg)",
        "gate_speed": {"es": "~1 µs (1Q/2Q), ~100 µs reconfiguración", "en": "~1 µs (1Q/2Q), ~100 µs array reconfiguration"},
        "connectivity": {"es": "Dinámica reconfigurable en 2D/3D", "en": "Dynamically reconfigurable 2D/3D connectivity"},
        "temperature": "~10 µK (átomos enfriados por láser) en vacío a 300 K",
        "leaders": "QuEra (Aquila / Gemini / Libra), Pasqal, Atom Computing, Harvard/MIT",
        "strengths": {
            "es": "Miles de átomos en paralelo en una sola cámara, transporte físico sin pérdida de coherencia ideal para códigos qLDPC transversales.",
            "en": "Thousands of identical atoms in one vacuum cell, coherent physical shuttling enabling transversal qLDPC operations.",
        },
        "bottlenecks": {
            "es": "Pérdida ocasional de átomos del arreglo, velocidad de reconfiguración y lectura por fluorescencia (~ms).",
            "en": "Probabilistic atom loss, reconfiguration latency, and millisecond fluorescence readout cycles.",
        },
    },
    {
        "id": "photonics",
        "name": {"es": "Computación Cuántica Fotónica (MBQC / GKP)", "en": "Photonic Quantum Computing (MBQC / GKP)"},
        "physical_qubit": {"es": "Fotones individuales (polarización/ruta) o estados comprimidos GKP", "en": "Single photons (dual-rail/path) or squeezed GKP modes"},
        "t1_t2": {"es": "Muy baja decoherencia; pérdida óptica es el error dominante", "en": "Negligible thermal decoherence; photon loss is dominant error"},
        "fidelity_1q": "> 99.9% (interferómetros integrados)",
        "fidelity_2q": "Probabilística (fusión lineal) o determinista con estados GKP",
        "gate_speed": {"es": "Picosegundos – nanosegundos (frecuencia de reloj óptica)", "en": "Picoseconds – nanoseconds (optical clock rates)"},
        "connectivity": {"es": "Redes de fibra óptica y entrelazamiento por fusión (MBQC)", "en": "Optical fiber routing & fusion-based entanglement (MBQC)"},
        "temperature": "300 K (chip fotónico) + 1–4 K (detectores SNSPD)",
        "leaders": "PsiQuantum, Xanadu (Aurora), Quandela, Orca",
        "strengths": {
            "es": "Integración natural con telecomunicaciones y redes cuánticas; chips fotónicos operan a temperatura ambiente.",
            "en": "Native compatibility with telecom fiber networks; silicon-photonic interferometers operate at room temperature.",
        },
        "bottlenecks": {
            "es": "Pérdida de fotones en acoplamientos chip-fibra y necesidad de multiplexación masiva para puertas deterministas.",
            "en": "Photon insertion loss at chip-fiber interfaces and massive multiplexing overhead for deterministic fusion.",
        },
    },
    {
        "id": "silicon_spin",
        "name": {"es": "Qubits de Espín en Silicio (Puntos Cuánticos)", "en": "Silicon Spin Qubits (Quantum Dots)"},
        "physical_qubit": {"es": "Espín de electrón o hueco confinado en Si/SiGe o FD-SOI", "en": "Single electron or hole spin confined in Si/SiGe or FD-SOI"},
        "t1_t2": {"es": "T1 ~ ms–s, T2* ~ 20 µs (²⁸Si isotópicamente puro)", "en": "T1 ~ ms–s, T2* ~ 20 µs (isotopically enriched ²⁸Si)"},
        "fidelity_1q": "99.9% – 99.98%",
        "fidelity_2q": "99.3% – 99.8%",
        "gate_speed": {"es": "50 – 200 ns", "en": "50 – 200 ns"},
        "connectivity": {"es": "Vecinos cercanos (arreglos 1D/2D densos, paso ~100 nm)", "en": "Nearest-neighbor (ultra-dense 1D/2D arrays, ~100 nm pitch)"},
        "temperature": "50 mK – 1.5 K (compatible con 'hot qubits')",
        "leaders": "Intel (Tunnel Falls), Diraq, QuTech, Silicon Quantum Computing",
        "strengths": {
            "es": "Densidad extrema (millones de qubits por cm²) y compatibilidad directa con líneas de fabricación CMOS industriales.",
            "en": "Extreme density (millions of qubits per cm²) and direct compatibility with industrial CMOS semiconductor fabs.",
        },
        "bottlenecks": {
            "es": "Variabilidad atómica/valles en el silicio y cableado denso para controles nanométricos de puerta.",
            "en": "Atomic-scale valley splitting disorder and dense fan-out wiring at ~100 nm pitch.",
        },
    },
    {
        "id": "topological",
        "name": {"es": "Qubits Topológicos (Modos de Majorana / Tetrones)", "en": "Topological Qubits (Majorana Zero Modes / Tetrons)"},
        "physical_qubit": {"es": "Paridad fermiónica no local en nanocables híbridos Al/InAs", "en": "Non-local fermion parity in hybrid superconductor-semiconductor nanowires"},
        "t1_t2": {"es": "Protección topológica intrínseca (fase experimental temprana)", "en": "Intrinsic topological noise suppression (early experimental stage)"},
        "fidelity_1q": "En caracterización (paridad por medición)",
        "fidelity_2q": "Trenzado basado en mediciones (measurement-based braiding)",
        "gate_speed": {"es": "Microsegundos (medición de paridad)", "en": "Microseconds (parity readout)"},
        "connectivity": {"es": "Arreglos de tetrones conectados por mediciones conjuntas", "en": "Tetron arrays coupled via joint parity measurements"},
        "temperature": "~20 – 50 mK",
        "leaders": "Microsoft Quantum (Majorana 1), Station Q, QuTech",
        "strengths": {
            "es": "Supresión exponencial de errores locales a nivel físico, reduciendo drásticamente la sobrecarga de QEC si madura.",
            "en": "Exponential physical suppression of local errors, promising radically lower QEC overhead if scaled reliably.",
        },
        "bottlenecks": {
            "es": "Dificultad extrema de ingeniería de materiales para evitar estados triviales de Andreev y demostrar puertas universales tolerantes.",
            "en": "Extreme materials-science challenge distinguishing true topological zero modes from disorder and validating universal gates.",
        },
    },
]
