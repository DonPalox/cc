"""Stage-2 Micro-Lesson Synthesizer: Gemini/OpenAI optional API with deterministic local fallback."""

from __future__ import annotations

import hashlib
import json
import logging
import uuid
from datetime import UTC, datetime
from typing import Any

import httpx
from pydantic import BaseModel, Field, model_validator

from app.config import Settings
from app.db.models import MicroLesson, RadarItem
from app.radar.classifier import SPEC_LABELS_ES

logger = logging.getLogger(__name__)


class _BiTextPayload(BaseModel):
    es: str = Field(min_length=1)
    en: str = Field(min_length=1)


class _MicroQuizPayload(BaseModel):
    id: str = Field(min_length=1)
    prompt: _BiTextPayload
    options: list[_BiTextPayload] = Field(min_length=2, max_length=6)
    correct_index: int = Field(ge=0)
    explanation: _BiTextPayload

    @model_validator(mode="after")
    def _check_index(self) -> _MicroQuizPayload:
        if self.correct_index >= len(self.options):
            raise ValueError("correct_index out of bounds for micro-lesson quiz")
        return self


class _SynthesizedMicroLessonPayload(BaseModel):
    specialization_id: str | None = None
    title_es: str = Field(min_length=1)
    title_en: str = Field(min_length=1)
    summary_es: str = Field(min_length=1)
    summary_en: str = Field(min_length=1)
    body_es: str = Field(min_length=1)
    body_en: str = Field(min_length=1)
    key_equations: list[str] = Field(default_factory=list)
    quiz: list[_MicroQuizPayload] = Field(min_length=1)
    generated_by: str = "deterministic"

SPEC_EQUATIONS: dict[str, list[str]] = {
    "spec-qec": [
        r"\varepsilon_L \propto \left(\frac{p}{p_{\text{th}}}\right)^{(d+1)/2}",
        r"S_i |\psi_L\rangle = +|\psi_L\rangle \quad \forall S_i \in \mathcal{S}",
    ],
    "spec-algorithms": [
        r"U_A = \begin{pmatrix} A/\alpha & * \\ * & * \end{pmatrix} \xrightarrow{\text{QSVT}} P(A/\alpha)",
        r"\text{QFT}|x\rangle = \frac{1}{\sqrt{2^n}}\sum_k e^{2\pi i xk / 2^n}|k\rangle",
    ],
    "spec-hardware": [
        r"\frac{1}{T_2} = \frac{1}{2T_1} + \frac{1}{T_\phi} \implies T_2 \le 2T_1",
        r"H_{\text{transmon}} = 4E_C (n - n_g)^2 - E_J \cos\varphi",
    ],
    "spec-software": [
        r"\mathcal{E}^{-1} = \sum_i \eta_i \mathcal{P}_i, \quad \gamma = \sum_i |\eta_i|",
    ],
    "spec-chemistry": [
        r"H = \sum_{pq} h_{pq} a_p^\dagger a_q + \frac{1}{2}\sum_{pqrs} h_{pqrs} a_p^\dagger a_q^\dagger a_r a_s",
    ],
    "spec-crypto": [
        r"\text{QBER}_{\text{BB84+Eve}} = 25\%, \quad \text{NIST FIPS 203 (ML-KEM)}",
    ],
    "spec-qml": [
        r"\frac{\partial \langle H \rangle}{\partial \theta} = \frac{1}{2}\left[\langle H \rangle_{\theta + \pi/2} - \langle H \rangle_{\theta - \pi/2}\right]",
    ],
    "spec-qcvv": [
        r"F(m) = A\,p^m + B, \qquad r_{\text{EPC}} = \frac{d-1}{d}(1 - p)",
        r"\Omega_Q(t) = -\frac{\lambda}{\alpha}\,\dot{\Omega}_I(t), \qquad R_{ij} = \frac{1}{d}\operatorname{Tr}(P_i \mathcal{E}(P_j))",
    ],
    "spec-qit-tn": [
        r"\hat{\rho} = \bigotimes_{j=1}^n \left(3 U_j^\dagger |b_j\rangle\langle b_j| U_j - I\right), \qquad N = O\!\left(\frac{4^k \log M}{\epsilon^2}\right)",
        r"S(\rho_A) \le \log_2 \chi, \qquad \|\mathcal{E}_1 - \mathcal{E}_2\|_\diamond",
    ],
    "spec-ftqc-eng": [
        r"\varepsilon_L(d) \approx 0.1\left(\frac{p}{p_{\text{th}}}\right)^{\frac{d+1}{2}}, \qquad N_T(R_z,\epsilon) \approx 3\log_2(1/\epsilon)",
        r"\Delta\theta \ge \frac{1}{\sqrt{\nu F_Q}}, \qquad P(\text{anc}=1) = \sin^2((2k+1)\theta_a)",
    ],
}


def _deterministic_micro_lesson(item: RadarItem) -> dict[str, Any]:
    specs = json.loads(item.specialization_ids_json or '["spec-algorithms"]')
    primary_spec = specs[0] if specs else "spec-algorithms"
    spec_label_es = SPEC_LABELS_ES.get(primary_spec, primary_spec)
    modules = json.loads(item.module_ids_json or "[]")
    tags = json.loads(item.tags_json or "[]")

    equations = SPEC_EQUATIONS.get(primary_spec, SPEC_EQUATIONS["spec-algorithms"])
    mods_text = ", ".join(modules) if modules else primary_spec
    tags_text = ", ".join(tags) if tags else "quantum-frontier"

    body_es = (
        f"### Contexto en la Academia\n"
        f"Esta actualización de **{item.source}** (`{item.published_at}`) impacta directamente la especialización **{spec_label_es}** "
        f"(módulos relacionados: `{mods_text}`).\n\n"
        f"### Resumen Técnico\n{item.summary_es}\n\n"
        f"### Cómo conectarlo con lo aprendido\n"
        f"Revisa los conceptos clave detectados (`{tags_text}`) y evalúa qué cuello de botella resuelve: "
        f"tasa de error físico/lógico, profundidad de compuertas T, complejidad asintótica o migración criptográfica.\n\n"
        f"### Checklist de Lectura Crítica\n"
        f"- **Régimen operativo:** ¿El resultado opera en régimen NISQ (con mitigación ZNE/PEC y overhead exponencial $\\gamma^{{2L}}$) o en régimen FTQC bajo el umbral $p < p_{{\\text{{th}}}}$?\n"
        f"- **Métrica principal:** Identifica si la mejora reportada reduce la tasa de error lógico $\\varepsilon_L(d)$, el volumen de estados mágicos $|T\\rangle$, o la complejidad muestral $O(\\log M / \\epsilon^2)$.\n"
        f"- **Frontera clásica:** Contrasta la ventaja reclamada frente al mejor algoritmo clásico conocido (redes tensoriales MPS/PEPS, estabilizadores de Gottesman-Knill o Monte Carlo clásico)."
    )
    body_en = (
        f"### Academy Context\n"
        f"This update from **{item.source}** (`{item.published_at}`) directly connects to **{primary_spec}** "
        f"(curriculum modules: `{mods_text}`).\n\n"
        f"### Technical Brief\n{item.summary_en}\n\n"
        f"### Study Lens\n"
        f"Review the detected concepts (`{tags_text}`) and examine which quantum bottleneck is addressed: "
        f"logical error suppression, circuit depth / T-count, asymptotic complexity, or cryptographic resilience.\n\n"
        f"### Critical Reading Checklist\n"
        f"- **Operating regime:** Does this work target the NISQ regime (relying on ZNE/PEC mitigation with $\\gamma^{{2L}}$ sampling overhead) or fault-tolerant execution below threshold $p < p_{{\\text{{th}}}}$?\n"
        f"- **Key figure of merit:** Verify whether the primary gain lowers the logical error rate $\\varepsilon_L(d)$, compresses magic-state $|T\\rangle$ factory volume, or improves sample complexity.\n"
        f"- **Classical baseline:** Benchmark the claimed advantage against state-of-the-art classical methods (MPS/PEPS tensor networks, Clifford stabilizer simulation, or classical Monte Carlo)."
    )

    seed_bytes = hashlib.sha256(f"{item.id}:{item.title}".encode()).digest()
    q1_target = seed_bytes[0] % 4
    q2_target = (seed_bytes[1] % 3 + q1_target + 1) % 4

    q1_options = [
        {
            "es": f"{spec_label_es} (vinculado a los módulos curriculares {mods_text} y etiquetas {tags_text})",
            "en": f"{primary_spec} (linked to curriculum modules {mods_text} and technical tags {tags_text})",
        },
        {
            "es": "Compilación clásica de sombreadores gráficos rasterizados sin operadores unitarios ni espacio de Hilbert",
            "en": "Classical raster graphics shader compilation without unitary operators or Hilbert-space statevectors",
        },
        {
            "es": "Optimización puramente termodinámica de motores de combustión interna sin efectos de coherencia cuántica",
            "en": "Purely classical thermodynamic optimization of combustion engines without quantum coherence effects",
        },
        {
            "es": "Enrutamiento estático de paquetes TCP/IP convencionales sin protocolos QKD ni algoritmos post-cuánticos",
            "en": "Static routing of conventional TCP/IP network packets without QKD protocols or post-quantum algorithms",
        },
    ]
    q1_options[0], q1_options[q1_target] = q1_options[q1_target], q1_options[0]

    q2_options = [
        {
            "es": "Identificar si opera en régimen NISQ o FTQC, qué métrica física/lógica optimiza y contra qué frontera clásica (MPS/Clifford) compite",
            "en": "Identifying whether it operates in NISQ or FTQC, which physical/logical metric it optimizes, and its classical tensor-network baseline",
        },
        {
            "es": "Asumir que cualquier circuito cuántico publicado alcanza aceleración exponencial universal sin verificar el costo de carga de datos ni el ruido",
            "en": "Assuming every published quantum circuit achieves universal exponential speedup without checking data-loading overhead or noise",
        },
        {
            "es": "Descartar por completo los postulados de unitariedad y la regla de Born porque cada artículo redefine el álgebra lineal desde cero",
            "en": "Discarding unitarity and Born's rule completely because each new paper redefines complex linear algebra from scratch",
        },
        {
            "es": "Reemplazar la validación experimental de fidelidades y barras de error por el conteo superficial de qubits físicos sin corrección QEC",
            "en": "Replacing experimental fidelity and error-bar validation with a raw physical qubit count devoid of QEC error suppression",
        },
    ]
    q2_options[0], q2_options[q2_target] = q2_options[q2_target], q2_options[0]

    quiz = [
        {
            "id": "ml-q1",
            "prompt": {
                "es": f"¿A qué especialización principal del mapa curricular corresponde '{item.title[:80]}'?",
                "en": f"Which primary curriculum specialization does '{item.title[:80]}' belong to?",
            },
            "options": q1_options,
            "correct_index": q1_target,
            "explanation": {
                "es": f"Por sus términos clave ({tags_text}), el clasificador lo ubica en {spec_label_es}.",
                "en": f"Based on key terms ({tags_text}), this update maps directly to {primary_spec}.",
            },
        },
        {
            "id": "ml-q2",
            "prompt": {
                "es": "¿Qué criterio de la Checklist de Lectura Crítica es indispensable al evaluar este avance del Radar?",
                "en": "Which Critical Reading Checklist criterion is essential when evaluating this Radar breakthrough?",
            },
            "options": q2_options,
            "correct_index": q2_target,
            "explanation": {
                "es": "Todo análisis riguroso distingue entre mitigación NISQ y corrección FTQC, evalúa la métrica física/lógica real y compara contra fronteras clásicas.",
                "en": "Rigorous evaluation separates NISQ mitigation from FTQC error correction, checks the true figure of merit, and benchmarks against classical baselines.",
            },
        },
    ]

    return {
        "specialization_id": primary_spec,
        "title_es": f"Micro-lección: {item.title[:140]}",
        "title_en": f"Micro-Lesson: {item.title[:140]}",
        "summary_es": item.summary_es[:300],
        "summary_en": item.summary_en[:300],
        "body_es": body_es,
        "body_en": body_en,
        "key_equations": equations,
        "quiz": quiz,
        "generated_by": "deterministic",
    }


def _build_ai_prompt(item: RadarItem) -> str:
    return (
        "You are a Quantum Computing curriculum professor. Convert the following update into a rigorous bilingual "
        "(Spanish + English) Micro-Lesson JSON object with these exact keys:\n"
        '{"specialization_id": str, "title_es": str, "title_en": str, "summary_es": str, "summary_en": str, '
        '"body_es": str, "body_en": str, "key_equations": [str], "quiz": [{"id": str, "prompt": {"es": str, "en": str}, '
        '"options": [{"es": str, "en": str}, {"es": str, "en": str}, {"es": str, "en": str}, {"es": str, "en": str}], '
        '"correct_index": int, "explanation": {"es": str, "en": str}}]}\n\n'
        "Pedagogical requirements:\n"
        "1. Include a '### Checklist de Lectura Crítica' / '### Critical Reading Checklist' section in body_es and body_en.\n"
        "2. Vary `correct_index` across 0, 1, 2, 3 (never default all questions to 0) and write 4 plausible options of equal length.\n\n"
        f"Title: {item.title}\nSource: {item.source} ({item.published_at})\n"
        f"Summary: {item.summary_en}\n"
        f"Assigned Specializations: {item.specialization_ids_json}\n"
        "Return ONLY valid JSON without markdown code fences."
    )


async def _call_gemini(prompt: str, api_key: str) -> dict[str, Any]:
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"
    headers = {"x-goog-api-key": api_key}
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseMimeType": "application/json", "temperature": 0.3},
    }
    async with httpx.AsyncClient(timeout=25.0) as client:
        resp = await client.post(url, headers=headers, json=payload)
        resp.raise_for_status()
        data = resp.json()
        text = data["candidates"][0]["content"]["parts"][0]["text"]
        return json.loads(text)


async def _call_openai(prompt: str, api_key: str) -> dict[str, Any]:
    url = "https://api.openai.com/v1/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}"}
    payload = {
        "model": "gpt-4o-mini",
        "response_format": {"type": "json_object"},
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3,
    }
    async with httpx.AsyncClient(timeout=25.0) as client:
        resp = await client.post(url, headers=headers, json=payload)
        resp.raise_for_status()
        data = resp.json()
        text = data["choices"][0]["message"]["content"]
        return json.loads(text)


async def synthesize_micro_lesson(item: RadarItem, settings: Settings) -> MicroLesson:
    """Create a MicroLesson using configured LLM API or deterministic local fallback."""
    validated: dict[str, Any] | None = None
    provider = settings.ai_provider

    if provider == "gemini":
        try:
            raw = await _call_gemini(_build_ai_prompt(item), settings.gemini_api_key.strip())
            raw["generated_by"] = "gemini-2.5-flash"
            validated = _SynthesizedMicroLessonPayload.model_validate(raw).model_dump()
        except Exception as exc:
            logger.warning("Gemini micro-lesson synthesis fell back to deterministic: %s", type(exc).__name__)
            validated = None
    elif provider == "openai":
        try:
            raw = await _call_openai(_build_ai_prompt(item), settings.openai_api_key.strip())
            raw["generated_by"] = "gpt-4o-mini"
            validated = _SynthesizedMicroLessonPayload.model_validate(raw).model_dump()
        except Exception as exc:
            logger.warning("OpenAI micro-lesson synthesis fell back to deterministic: %s", type(exc).__name__)
            validated = None

    if validated is None:
        validated = _deterministic_micro_lesson(item)

    specs = json.loads(item.specialization_ids_json or '["spec-algorithms"]')
    spec_id = str(validated.get("specialization_id") or (specs[0] if specs else "spec-algorithms"))

    return MicroLesson(
        id=f"ml-{uuid.uuid4().hex[:12]}",
        radar_item_id=item.id,
        specialization_id=spec_id,
        title_es=str(validated.get("title_es", item.title))[:300],
        title_en=str(validated.get("title_en", item.title))[:300],
        summary_es=str(validated.get("summary_es", item.summary_es)),
        summary_en=str(validated.get("summary_en", item.summary_en)),
        body_es=str(validated.get("body_es", "")),
        body_en=str(validated.get("body_en", "")),
        key_equations_json=json.dumps(validated.get("key_equations", [])),
        quiz_json=json.dumps(validated.get("quiz", [])),
        generated_by=str(validated.get("generated_by", "deterministic"))[:40],
        created_at=datetime.now(UTC),
    )
