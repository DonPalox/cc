"""Summative Track Exams: conceptual, parametric quantitative, and live coding assessments."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field

from app.curriculum.schema import BiText, NumericQuestion, NumericVariant, QuizQuestion
from app.curriculum.service import get_tracks
from app.practice.schema import CodingChallenge, GradeResponse
from app.practice.service import get_challenge, list_challenges


class TrackExam(BaseModel):
    """Complete summative exam blueprint for one curriculum track."""

    id: str = Field(min_length=1)
    track_id: str = Field(min_length=1)
    title: BiText
    description: BiText
    duration_minutes: int = Field(ge=15, le=90)
    passing_score: int = Field(default=75, ge=50, le=100)
    conceptual_questions: list[QuizQuestion] = Field(min_length=3)
    quantitative_problems: list[NumericQuestion] = Field(min_length=2)
    coding_challenge_id: str = Field(min_length=1)


_QUANTITATIVE_BANK: dict[str, list[NumericQuestion]] = {
    "core-pre0": [
        NumericQuestion(
            id="num-exam-core-pre0-modulus",
            prompt=BiText(
                es="Dado el número complejo $z = {a} - {b}i$, calcula su módulo al cuadrado exacto $|z|^2 = z^* z$.",
                en="Given the complex number $z = {a} - {b}i$, compute its exact squared modulus $|z|^2 = z^* z$.",
            ),
            unit="",
            numeric_answer=25.0,
            tolerance=0.01,
            formula_hint=BiText(
                es="$|a - bi|^2 = a^2 + b^2$",
                en="$|a - bi|^2 = a^2 + b^2$",
            ),
            explanation=BiText(
                es="El producto por el conjugado $(a - bi)(a + bi)$ es $a^2 + b^2$, siempre real y no negativo.",
                en="Multiplying by the complex conjugate $(a - bi)(a + bi)$ yields $a^2 + b^2 \\ge 0$.",
            ),
            misconception_tag="complex-modulus-square",
            variants=[
                NumericVariant(params={"a": 3, "b": 4}, numeric_answer=25.0),
                NumericVariant(params={"a": 6, "b": 8}, numeric_answer=100.0),
                NumericVariant(params={"a": 5, "b": 12}, numeric_answer=169.0),
            ],
        ),
        NumericQuestion(
            id="num-exam-core-pre0-kron-dim",
            prompt=BiText(
                es="Si combinas un vector $u$ de longitud $d_1 = {d1}$ con un vector $v$ de longitud $d_2 = {d2}$ mediante `np.kron(u, v)`, ¿cuántas componentes tiene el vector compuesto resultante?",
                en="Combining vector $u$ of length $d_1 = {d1}$ with vector $v$ of length $d_2 = {d2}$ via `np.kron(u, v)` returns a composite vector of how many components?",
            ),
            unit="components",
            numeric_answer=8.0,
            tolerance=0.01,
            formula_hint=BiText(
                es="$\\dim(u \\otimes v) = d_1 \\cdot d_2$",
                en="$\\dim(u \\otimes v) = d_1 \\cdot d_2$",
            ),
            explanation=BiText(
                es="El producto de Kronecker multiplica dimensiones ($d_1 \\cdot d_2$), nunca las suma.",
                en="The Kronecker product multiplies vector dimensions ($d_1 \\cdot d_2$), never adds them.",
            ),
            misconception_tag="tensor-dimension-2n",
            variants=[
                NumericVariant(params={"d1": 2, "d2": 4}, numeric_answer=8.0),
                NumericVariant(params={"d1": 4, "d2": 4}, numeric_answer=16.0),
                NumericVariant(params={"d1": 4, "d2": 8}, numeric_answer=32.0),
            ],
        ),
    ],
    "core-math": [
        NumericQuestion(
            id="num-exam-core-math-norm",
            prompt=BiText(
                es="Dado el estado sin normalizar $|\\psi\\rangle = {a}|0\\rangle + {b}i|1\\rangle$, calcula la probabilidad exacta de medir $|1\\rangle$ tras normalizar (valor entre 0 y 1).",
                en="Given the unnormalized ket $|\\psi\\rangle = {a}|0\\rangle + {b}i|1\\rangle$, compute the exact probability of measuring $|1\\rangle$ after normalization (between 0 and 1).",
            ),
            unit="",
            numeric_answer=0.64,
            tolerance=0.005,
            formula_hint=BiText(
                es="$P(1) = |{b}i|^2 / (|{a}|^2 + |{b}i|^2)$",
                en="$P(1) = |{b}i|^2 / (|{a}|^2 + |{b}i|^2)$",
            ),
            explanation=BiText(
                es="La norma al cuadrado es $a^2 + b^2$, por lo que $P(1) = b^2 / (a^2 + b^2)$.",
                en="The squared norm is $a^2 + b^2$, giving $P(1) = b^2 / (a^2 + b^2)$.",
            ),
            misconception_tag="bra-conjugation",
            variants=[
                NumericVariant(params={"a": 3, "b": 4}, numeric_answer=0.64),
                NumericVariant(params={"a": 1, "b": 2}, numeric_answer=0.80),
                NumericVariant(params={"a": 5, "b": 12}, numeric_answer=144.0 / 169.0),
            ],
        ),
        NumericQuestion(
            id="num-exam-core-math-hilbert",
            prompt=BiText(
                es="¿Cuántas amplitudes complejas componen el vector de estado puro de un registro de $n = {n}$ qubits en $(\\mathbb{{C}}^2)^{{\\otimes {n}}}$?",
                en="How many complex amplitudes form the pure statevector of an $n = {n}$-qubit register in $(\\mathbb{{C}}^2)^{{\\otimes {n}}}$?",
            ),
            unit="amplitudes",
            numeric_answer=64.0,
            tolerance=0.01,
            formula_hint=BiText(es="$\\dim(\\mathcal{H}) = 2^n$", en="$\\dim(\\mathcal{H}) = 2^n$"),
            explanation=BiText(
                es="Cada qubit duplica la dimensión tensorial: $\\dim = 2^n$.",
                en="Each qubit doubles the tensor-product dimension: $\\dim = 2^n$.",
            ),
            misconception_tag="tensor-dimension-2n",
            variants=[
                NumericVariant(params={"n": 6}, numeric_answer=64.0),
                NumericVariant(params={"n": 8}, numeric_answer=256.0),
                NumericVariant(params={"n": 10}, numeric_answer=1024.0),
            ],
        ),
    ],
    "core-qm": [
        NumericQuestion(
            id="num-exam-core-qm-purity",
            prompt=BiText(
                es="Un qubit decoherente tiene vector de Bloch de longitud $r = {r}$. Calcula su pureza $\\operatorname{{Tr}}(\\rho^2) = \\frac{{1 + r^2}}{{2}}$.",
                en="A decohering qubit has Bloch vector length $r = {r}$. Compute its purity $\\operatorname{{Tr}}(\\rho^2) = \\frac{{1 + r^2}}{{2}}$.",
            ),
            unit="",
            numeric_answer=0.68,
            tolerance=0.005,
            formula_hint=BiText(
                es="$\\operatorname{Tr}(\\rho^2) = (1 + r^2)/2$",
                en="$\\operatorname{Tr}(\\rho^2) = (1 + r^2)/2$",
            ),
            explanation=BiText(
                es="Para $\\rho = \\frac{1}{2}(I + \\vec{r}\\cdot\\vec{\\sigma})$, se cumple $\\operatorname{Tr}(\\rho^2) = \\frac{1+r^2}{2}$.",
                en="For $\\rho = \\frac{1}{2}(I + \\vec{r}\\cdot\\vec{\\sigma})$, purity equals $(1+r^2)/2$.",
            ),
            misconception_tag="purity-vs-trace",
            variants=[
                NumericVariant(params={"r": 0.6}, numeric_answer=0.68),
                NumericVariant(params={"r": 0.8}, numeric_answer=0.82),
                NumericVariant(params={"r": 0.4}, numeric_answer=0.58),
            ],
        ),
        NumericQuestion(
            id="num-exam-core-qm-t2-bound",
            prompt=BiText(
                es="Si un qubit superconductor tiene relajación de energía $T_1 = {t1}\\,\\mu\\text{{s}}$, ¿cuál es el máximo físico teórico para $T_2$?",
                en="If a superconducting qubit has energy relaxation time $T_1 = {t1}\\,\\mu\\text{{s}}$, what is the theoretical upper bound on $T_2$?",
            ),
            unit="us",
            numeric_answer=170.0,
            tolerance=0.1,
            formula_hint=BiText(es="$T_2 \\le 2T_1$", en="$T_2 \\le 2T_1$"),
            explanation=BiText(
                es="Como $1/T_2 = 1/(2T_1) + 1/T_\\phi$ y $1/T_\\phi \\ge 0$, el límite superior es $T_2 = 2T_1$.",
                en="Because $1/T_2 = 1/(2T_1) + 1/T_\\phi$ with $1/T_\\phi \\ge 0$, the physical bound is $T_2 = 2T_1$.",
            ),
            misconception_tag="t1-t2-decoherence",
            variants=[
                NumericVariant(params={"t1": 85}, numeric_answer=170.0),
                NumericVariant(params={"t1": 120}, numeric_answer=240.0),
                NumericVariant(params={"t1": 210}, numeric_answer=420.0),
            ],
        ),
    ],
    "core-programming": [
        NumericQuestion(
            id="num-exam-core-prog-shot-std",
            prompt=BiText(
                es="En un simulador ideal sin ruido físico, mides un qubit en $|+\\rangle$ durante $N = {shots}$ disparos. ¿Cuál es la desviación estándar teórica $\\sigma_p$ de la frecuencia observada de `'1'`?",
                en="On a noiseless ideal simulator, you measure $|+\\rangle$ for $N = {shots}$ shots. What is the theoretical standard deviation $\\sigma_p$ of the observed `'1'` frequency?",
            ),
            unit="",
            numeric_answer=0.05,
            tolerance=0.001,
            formula_hint=BiText(
                es="$\\sigma_p = \\sqrt{p(1-p)/N}$ con $p = 0.5$",
                en="$\\sigma_p = \\sqrt{p(1-p)/N}$ with $p = 0.5$",
            ),
            explanation=BiText(
                es="Para $p=0.5$, $\\sigma_p = 0.5 / \\sqrt{N}$.",
                en="For $p=0.5$, $\\sigma_p = 0.5 / \\sqrt{N}$.",
            ),
            misconception_tag="shot-noise",
            variants=[
                NumericVariant(params={"shots": 100}, numeric_answer=0.05),
                NumericVariant(params={"shots": 2500}, numeric_answer=0.01),
                NumericVariant(params={"shots": 10000}, numeric_answer=0.005),
            ],
        ),
        NumericQuestion(
            id="num-exam-core-prog-little-endian",
            prompt=BiText(
                es="En Qiskit 2.x creas `qc = QuantumCircuit(4)` en $|0000\\rangle$ y aplicas `qc.x(0)` junto con `qc.x({k})`. ¿Qué valor entero decimal representa el bitstring resultante?",
                en="In Qiskit 2.x you initialize `qc = QuantumCircuit(4)` in $|0000\\rangle$ and apply `qc.x(0)` plus `qc.x({k})`. What decimal integer does the resulting bitstring represent?",
            ),
            unit="",
            numeric_answer=5.0,
            tolerance=0.01,
            formula_hint=BiText(
                es="Convención little-endian: qubit $q_j$ aporta $2^j$",
                en="Little-endian convention: qubit $q_j$ contributes $2^j$",
            ),
            explanation=BiText(
                es="En orden little-endian $|q_3 q_2 q_1 q_0\\rangle$, activar $q_0$ y $q_k$ da $2^0 + 2^k = 1 + 2^k$.",
                en="Under little-endian $|q_3 q_2 q_1 q_0\\rangle$, flipping $q_0$ and $q_k$ gives $2^0 + 2^k = 1 + 2^k$.",
            ),
            misconception_tag="little-endian",
            variants=[
                NumericVariant(params={"k": 1}, numeric_answer=3.0),
                NumericVariant(params={"k": 2}, numeric_answer=5.0),
                NumericVariant(params={"k": 3}, numeric_answer=9.0),
            ],
        ),
    ],
    "spec-algorithms": [
        NumericQuestion(
            id="num-exam-algo-grover-k",
            prompt=BiText(
                es="Buscas 1 único elemento marcado en una base no estructurada de $N = 2^{{{n}}}$ estados mediante Grover. ¿Cuál es el entero más cercano al número óptimo de iteraciones $k_{{\\text{{opt}}}} = \\lfloor \\frac{{\\pi}}{{4}}\\sqrt{{N}} \\rfloor$?",
                en="You search for 1 marked item among $N = 2^{{{n}}}$ unstructured states using Grover's algorithm. What is $\\lfloor \\frac{{\\pi}}{{4}}\\sqrt{{N}} \\rfloor$?",
            ),
            unit="iterations",
            numeric_answer=6.0,
            tolerance=0.1,
            formula_hint=BiText(
                es="$k_{\\text{opt}} = \\lfloor (\\pi/4) 2^{n/2} \\rfloor$",
                en="$k_{\\text{opt}} = \\lfloor (\\pi/4) 2^{n/2} \\rfloor$",
            ),
            explanation=BiText(
                es="Cada iteración rota $2\\theta \\approx 2/\\sqrt{N}$ hacia $|w\\rangle$, alcanzando $\\pi/2$ en $\\lfloor \\frac{\\pi}{4}\\sqrt{N} \\rfloor$ pasos.",
                en="Each Grover step rotates by $2\\theta \\approx 2/\\sqrt{N}$ toward $|w\\rangle$, reaching $\\pi/2$ at $\\lfloor \\frac{\\pi}{4}\\sqrt{N} \\rfloor$.",
            ),
            misconception_tag="grover-overrotation",
            variants=[
                NumericVariant(params={"n": 6}, numeric_answer=6.0),
                NumericVariant(params={"n": 8}, numeric_answer=12.0),
                NumericVariant(params={"n": 10}, numeric_answer=25.0),
            ],
        ),
        NumericQuestion(
            id="num-exam-algo-qpe-prec",
            prompt=BiText(
                es="En Estimación Cuántica de Fase (QPE), necesitas $m = {m}$ bits exactos de precisión con probabilidad de fallo $\\varepsilon \\le 0.01$. Usando $t = m + \\lceil \\log_2(2 + \\frac{{1}}{{2\\varepsilon}}) \\rceil$, ¿cuántos qubits de control $t$ necesitas?",
                en="In Quantum Phase Estimation (QPE), you need $m = {m}$ bits of precision with failure probability $\\varepsilon \\le 0.01$. Using $t = m + \\lceil \\log_2(2 + \\frac{{1}}{{2\\varepsilon}}) \\rceil$, how many control qubits $t$ are required?",
            ),
            unit="qubits",
            numeric_answer=10.0,
            tolerance=0.1,
            formula_hint=BiText(
                es="$\\log_2(52) \\in (5, 6) \\implies \\lceil \\log_2(52) \\rceil = 6$",
                en="$\\log_2(52) \\in (5, 6) \\implies \\lceil \\log_2(52) \\rceil = 6$",
            ),
            explanation=BiText(
                es="Para $\\varepsilon = 0.01$, $2 + 1/(2\\varepsilon) = 52$, cuyo techo en base 2 es $6$; luego $t = m + 6$.",
                en="At $\\varepsilon = 0.01$, $2 + 1/(2\\varepsilon) = 52$ yields $\\lceil \\log_2(52) \\rceil = 6$, so $t = m + 6$.",
            ),
            variants=[
                NumericVariant(params={"m": 4}, numeric_answer=10.0),
                NumericVariant(params={"m": 6}, numeric_answer=12.0),
                NumericVariant(params={"m": 8}, numeric_answer=14.0),
            ],
        ),
    ],
    "spec-hardware": [
        NumericQuestion(
            id="num-exam-hw-coherence-ops",
            prompt=BiText(
                es="Una plataforma tiene tiempo de coherencia $T_2 = {t2}\\,\\mu\\text{{s}}$ y duración de puerta de 2 qubits $t_{{2Q}} = {t2q}\\,\\text{{ns}}$. ¿Cuántas puertas secuenciales de 2 qubits caben dentro de $T_2$ ($\\lfloor T_2 / t_{{2Q}} \\rfloor$)?",
                en="A QPU has coherence time $T_2 = {t2}\\,\\mu\\text{{s}}$ and 2-qubit gate duration $t_{{2Q}} = {t2q}\\,\\text{{ns}}$. How many sequential 2Q gates fit inside $T_2$ ($\\lfloor T_2 / t_{{2Q}} \\rfloor$)?",
            ),
            unit="gates",
            numeric_answer=2500.0,
            tolerance=1.0,
            formula_hint=BiText(
                es="Convierte $T_2(\\mu\\text{s}) \\times 1000$ a nanosegundos antes de dividir.",
                en="Convert $T_2(\\mu\\text{s}) \\times 1000$ to nanoseconds before dividing.",
            ),
            explanation=BiText(
                es="$N_{\\text{ops}} = (T_2 \\times 1000\\,\\text{ns}) / t_{2Q}$.",
                en="$N_{\\text{ops}} = (T_2 \\times 1000\\,\\text{ns}) / t_{2Q}$.",
            ),
            variants=[
                NumericVariant(params={"t2": 150, "t2q": 60}, numeric_answer=2500.0),
                NumericVariant(params={"t2": 180, "t2q": 90}, numeric_answer=2000.0),
                NumericVariant(params={"t2": 120, "t2q": 80}, numeric_answer=1500.0),
            ],
        ),
        NumericQuestion(
            id="num-exam-hw-fidelity-chain",
            prompt=BiText(
                es="Un circuito ejecuta $N_{{2Q}} = {n}$ puertas de 2 qubits secuenciales, cada una con tasa de error $\\epsilon_{{2Q}} = {eps}$. Estima la fidelidad global mediante $(1 - \\epsilon_{{2Q}})^{{N_{{2Q}}}}$.",
                en="A circuit runs $N_{{2Q}} = {n}$ sequential 2-qubit gates, each with error rate $\\epsilon_{{2Q}} = {eps}$. Estimate overall fidelity via $(1 - \\epsilon_{{2Q}})^{{N_{{2Q}}}}$.",
            ),
            unit="",
            numeric_answer=0.9047,
            tolerance=0.005,
            formula_hint=BiText(
                es="$F \\approx (1 - \\epsilon_{2Q})^{N_{2Q}}$",
                en="$F \\approx (1 - \\epsilon_{2Q})^{N_{2Q}}$",
            ),
            explanation=BiText(
                es="Los errores independientes decaen multiplicativamente como $(1 - \\epsilon_{2Q})^{N_{2Q}}$.",
                en="Independent gate errors decay multiplicatively as $(1 - \\epsilon_{2Q})^{N_{2Q}}$.",
            ),
            variants=[
                NumericVariant(params={"eps": 0.002, "n": 50}, numeric_answer=0.998**50),
                NumericVariant(params={"eps": 0.005, "n": 40}, numeric_answer=0.995**40),
                NumericVariant(params={"eps": 0.001, "n": 100}, numeric_answer=0.999**100),
            ],
        ),
    ],
    "spec-qec": [
        NumericQuestion(
            id="num-exam-qec-surface-qubits",
            prompt=BiText(
                es="¿Cuántos qubits físicos totales (datos + ancillas de síndrome) forman un parche de Surface Code rotado de distancia $d = {d}$ ($2d^2 - 1$)?",
                en="How many total physical qubits (data + syndrome ancillas) compose a single rotated Surface Code patch of distance $d = {d}$ ($2d^2 - 1$)?",
            ),
            unit="qubits",
            numeric_answer=49.0,
            tolerance=0.1,
            formula_hint=BiText(
                es="$d^2$ datos + $(d^2 - 1)$ ancillas $= 2d^2 - 1$",
                en="$d^2$ data + $(d^2 - 1)$ ancillas $= 2d^2 - 1$",
            ),
            explanation=BiText(
                es="Un parche rotado usa $d^2$ qubits de datos y $d^2 - 1$ estabilizadores ancilla.",
                en="A rotated patch uses $d^2$ data qubits and $d^2 - 1$ ancilla stabilizers.",
            ),
            misconception_tag="qec-singleton-distance",
            variants=[
                NumericVariant(params={"d": 3}, numeric_answer=17.0),
                NumericVariant(params={"d": 5}, numeric_answer=49.0),
                NumericVariant(params={"d": 7}, numeric_answer=97.0),
            ],
        ),
        NumericQuestion(
            id="num-exam-qec-suppression",
            prompt=BiText(
                es="Usando la ley de supresión $\\varepsilon_L(d) \\approx 0.1\\,(p / p_{{\\text{{th}}}})^{{(d+1)/2}}$ con $p_{{\\text{{th}}}} = 0.01$, calcula $\\varepsilon_L$ (expresado en unidades de $10^{{-4}}$) para $p = {p}$ y $d = {d}$.",
                en="Using $\\varepsilon_L(d) \\approx 0.1\\,(p / p_{{\\text{{th}}}})^{{(d+1)/2}}$ with $p_{{\\text{{th}}}} = 0.01$, compute $\\varepsilon_L$ (in units of $10^{{-4}}$) for $p = {p}$ and $d = {d}$.",
            ),
            unit="x1e-4",
            numeric_answer=1.0,
            tolerance=0.05,
            formula_hint=BiText(
                es="Multiplica $\\varepsilon_L$ por $10^4$ para reportar en unidades de $10^{-4}$.",
                en="Multiply $\\varepsilon_L$ by $10^4$ to report in units of $10^{-4}$.",
            ),
            explanation=BiText(
                es="Sustituyendo $(p/0.01)^{(d+1)/2}$ y multiplicando por $0.1 \\times 10^4 = 1000$ se obtiene el error en $10^{-4}$.",
                en="Evaluating $0.1(p/0.01)^{(d+1)/2} \\times 10^4$ gives the logical error rate per round in $10^{-4}$.",
            ),
            variants=[
                NumericVariant(params={"p": 0.001, "d": 5}, numeric_answer=1.0),
                NumericVariant(params={"p": 0.002, "d": 5}, numeric_answer=8.0),
                NumericVariant(params={"p": 0.001, "d": 3}, numeric_answer=10.0),
            ],
        ),
    ],
    "spec-software": [
        NumericQuestion(
            id="num-exam-sw-swap-cnot",
            prompt=BiText(
                es="El enrutador SABRE inserta {k} compuertas `SWAP` para mapear un circuito a conectividad Heavy-Hex. Al descomponerlas en `CNOT` nativas, ¿cuántas `CNOT` adicionales se introducen?",
                en="The SABRE router inserts {k} `SWAP` gates to fit Heavy-Hex connectivity. When decomposed into native `CNOT` gates, how many extra `CNOT` gates are added?",
            ),
            unit="CNOTs",
            numeric_answer=12.0,
            tolerance=0.1,
            formula_hint=BiText(
                es="Cada `SWAP` equivale a 3 `CNOT` alternadas.",
                en="Each `SWAP` decomposes into 3 alternating `CNOT` gates.",
            ),
            explanation=BiText(
                es="La identidad $\\text{SWAP}(a,b) = \\text{CX}(a,b)\\text{CX}(b,a)\\text{CX}(a,b)$ cuesta 3 CNOT por SWAP.",
                en="Since $\\text{SWAP}(a,b) = \\text{CX}(a,b)\\text{CX}(b,a)\\text{CX}(a,b)$, cost is $3k$.",
            ),
            variants=[
                NumericVariant(params={"k": 4}, numeric_answer=12.0),
                NumericVariant(params={"k": 7}, numeric_answer=21.0),
                NumericVariant(params={"k": 11}, numeric_answer=33.0),
            ],
        ),
        NumericQuestion(
            id="num-exam-sw-zne-extrap",
            prompt=BiText(
                es="En Zero-Noise Extrapolation (ZNE) lineal mides $\\langle H \\rangle(\\lambda=1) = {e1}$ y a ruido escalado $\\lambda = {c}$ obtienes $\\langle H \\rangle({c}) = {ec}$. Calcula el valor extrapolado a ruido cero $\\hat{{E}}(0)$.",
                en="In linear Zero-Noise Extrapolation (ZNE) you measure $\\langle H \\rangle(\\lambda=1) = {e1}$ and at noise scale $\\lambda = {c}$ you measure $\\langle H \\rangle({c}) = {ec}$. Compute the zero-noise extrapolated estimate $\\hat{{E}}(0)$.",
            ),
            unit="Ha",
            numeric_answer=-0.95,
            tolerance=0.005,
            formula_hint=BiText(
                es="$\\hat{E}(0) = \\frac{c E(1) - E(c)}{c - 1}$",
                en="$\\hat{E}(0) = \\frac{c E(1) - E(c)}{c - 1}$",
            ),
            explanation=BiText(
                es="La recta que pasa por $(1, E(1))$ y $(c, E(c))$ corta el eje $\\lambda=0$ en $(c E(1) - E(c))/(c - 1)$.",
                en="The line through $(1, E(1))$ and $(c, E(c))$ intercepts $\\lambda=0$ at $(c E(1) - E(c))/(c - 1)$.",
            ),
            variants=[
                NumericVariant(params={"c": 3, "e1": -0.80, "ec": -0.50}, numeric_answer=-0.95),
                NumericVariant(params={"c": 3, "e1": -0.70, "ec": -0.40}, numeric_answer=-0.85),
                NumericVariant(params={"c": 2, "e1": -0.85, "ec": -0.72}, numeric_answer=-0.98),
            ],
        ),
    ],
    "spec-chemistry": [
        NumericQuestion(
            id="num-exam-chem-jw-qubits",
            prompt=BiText(
                es="Un espacio activo molecular posee $N_{{\\text{{orb}}}} = {n_orb}$ orbitales espaciales (con espín $\\alpha$ y $\\beta$ por orbital). Bajo Jordan-Wigner sin reducción de simetrías, ¿cuántos qubits requiere?",
                en="A molecular active space has $N_{{\\text{{orb}}}} = {n_orb}$ spatial orbitals (each holding spin $\\alpha$ and $\\beta$). Under Jordan-Wigner without tapering, how many qubits are needed?",
            ),
            unit="qubits",
            numeric_answer=8.0,
            tolerance=0.1,
            formula_hint=BiText(
                es="1 qubit por cada espín-orbital ($2 N_{\\text{orb}}$)",
                en="1 qubit per spin-orbital ($2 N_{\\text{orb}}$)",
            ),
            explanation=BiText(
                es="Cada orbital espacial alberga 2 espín-orbitales ($\\uparrow, \\downarrow$), requiriendo $2 N_{\\text{orb}}$ qubits.",
                en="Each spatial orbital holds 2 spin-orbitals ($\\uparrow, \\downarrow$), needing $2 N_{\\text{orb}}$ qubits.",
            ),
            variants=[
                NumericVariant(params={"n_orb": 4}, numeric_answer=8.0),
                NumericVariant(params={"n_orb": 6}, numeric_answer=12.0),
                NumericVariant(params={"n_orb": 10}, numeric_answer=20.0),
            ],
        ),
        NumericQuestion(
            id="num-exam-chem-err-mha",
            prompt=BiText(
                es="La energía exacta FCI es $E_0 = {e0}\\,\\text{{Ha}}$ y tu VQE converge a $E_{{\\text{{VQE}}}} = {evqe}\\,\\text{{Ha}}$. Calcula el error energético absoluto en mili-Hartrees (`mHa`).",
                en="The exact FCI energy is $E_0 = {e0}\\,\\text{{Ha}}$ and VQE converges to $E_{{\\text{{VQE}}}} = {evqe}\\,\\text{{Ha}}$. Compute the absolute energy error in milli-Hartrees (`mHa`).",
            ),
            unit="mHa",
            numeric_answer=1.3,
            tolerance=0.05,
            formula_hint=BiText(
                es="$\\Delta E = |E_{\\text{VQE}} - E_0| \\times 1000$ mHa (precisión química $< 1.6$ mHa)",
                en="$\\Delta E = |E_{\\text{VQE}} - E_0| \\times 1000$ mHa (chemical accuracy $< 1.6$ mHa)",
            ),
            explanation=BiText(
                es="Multiplicando $|E_{\\text{VQE}} - E_0|$ por $1000$ se obtiene el error en mHa.",
                en="Multiplying $|E_{\\text{VQE}} - E_0|$ by $1000$ converts Hartrees to mHa.",
            ),
            variants=[
                NumericVariant(params={"e0": -1.8573, "evqe": -1.8560}, numeric_answer=1.3),
                NumericVariant(params={"e0": -1.1373, "evqe": -1.1361}, numeric_answer=1.2),
                NumericVariant(params={"e0": -7.8824, "evqe": -7.8805}, numeric_answer=1.9),
            ],
        ),
    ],
    "spec-crypto": [
        NumericQuestion(
            id="num-exam-crypto-bb84-qber",
            prompt=BiText(
                es="En un enlace QKD BB84, una espía Eve intercepta y reenvía aleatoriamente en base $Z$ o $X$ una fracción $f = {f}$ de los fotones transmitidos. ¿Qué QBER porcentual teórico (%) observarán Alice y Bob?",
                en="On a BB84 QKD link, eavesdropper Eve performs random $Z/X$ intercept-resend on a fraction $f = {f}$ of transmitted photons. What theoretical QBER (%) will Alice and Bob observe?",
            ),
            unit="%",
            numeric_answer=25.0,
            tolerance=0.2,
            formula_hint=BiText(
                es="$\\text{QBER} = 0.25 \\cdot f \\times 100\\%$",
                en="$\\text{QBER} = 0.25 \\cdot f \\times 100\\%$",
            ),
            explanation=BiText(
                es="Eve elige la base incorrecta el 50% de las veces y, en esos casos, induce error con probabilidad 50%: $0.5 \\times 0.5 \\times f = 0.25 f$.",
                en="Eve picks the wrong basis 50% of the time and causes a bit flip on 50% of those sifted bits: $0.25 f$.",
            ),
            misconception_tag="pqc-vs-qkd",
            variants=[
                NumericVariant(params={"f": 1.0}, numeric_answer=25.0),
                NumericVariant(params={"f": 0.6}, numeric_answer=15.0),
                NumericVariant(params={"f": 0.4}, numeric_answer=10.0),
            ],
        ),
        NumericQuestion(
            id="num-exam-crypto-grover-aes",
            prompt=BiText(
                es="¿Cuál es el nivel efectivo de seguridad asintótica (en bits de consultas $\\log_2$) de un cifrado simétrico AES-{k} frente a búsqueda cuántica de Grover?",
                en="What is the effective asymptotic query-security level (in bits $\\log_2$) of symmetric AES-{k} against quantum Grover search?",
            ),
            unit="bits",
            numeric_answer=128.0,
            tolerance=0.1,
            formula_hint=BiText(
                es="Grover reduce la búsqueda $2^k$ a $O(\\sqrt{2^k}) = O(2^{k/2})$.",
                en="Grover reduces $2^k$ search space to $O(\\sqrt{2^k}) = O(2^{k/2})$.",
            ),
            explanation=BiText(
                es="La aceleración cuadrática de Grover reduce a la mitad el exponente efectivo de seguridad simétrica ($k/2$).",
                en="Grover's quadratic speedup halves the effective symmetric key security exponent ($k/2$).",
            ),
            variants=[
                NumericVariant(params={"k": 128}, numeric_answer=64.0),
                NumericVariant(params={"k": 192}, numeric_answer=96.0),
                NumericVariant(params={"k": 256}, numeric_answer=128.0),
            ],
        ),
    ],
    "spec-qml": [
        NumericQuestion(
            id="num-exam-qml-param-shift",
            prompt=BiText(
                es="Para una puerta $R_y(\\theta)$, evalúas $\\langle H \\rangle(\\theta + \\pi/2) = {ep}$ y $\\langle H \\rangle(\\theta - \\pi/2) = {em}$. Calcula el gradiente exacto $\\frac{{\\partial \\langle H \\rangle}}{{\\partial \\theta}}$ por la regla de Parameter-Shift.",
                en="For an $R_y(\\theta)$ gate, you evaluate $\\langle H \\rangle(\\theta + \\pi/2) = {ep}$ and $\\langle H \\rangle(\\theta - \\pi/2) = {em}$. Compute the exact gradient $\\frac{{\\partial \\langle H \\rangle}}{{\\partial \\theta}}$ via the Parameter-Shift rule.",
            ),
            unit="",
            numeric_answer=0.5,
            tolerance=0.005,
            formula_hint=BiText(
                es="$\\partial_\\theta \\langle H \\rangle = \\frac{1}{2}[\\langle H \\rangle(\\theta+\\pi/2) - \\langle H \\rangle(\\theta-\\pi/2)]$",
                en="$\\partial_\\theta \\langle H \\rangle = \\frac{1}{2}[\\langle H \\rangle(\\theta+\\pi/2) - \\langle H \\rangle(\\theta-\\pi/2)]$",
            ),
            explanation=BiText(
                es="La regla de Parameter-Shift de generadores Pauli ($r=1/2$) da exactamente $(E_+ - E_-)/2$.",
                en="The Pauli-generator parameter-shift rule ($r=1/2$) gives $(E_+ - E_-)/2$ without discretization bias.",
            ),
            variants=[
                NumericVariant(params={"ep": 0.62, "em": -0.38}, numeric_answer=0.50),
                NumericVariant(params={"ep": -0.24, "em": 0.56}, numeric_answer=-0.40),
                NumericVariant(params={"ep": 0.84, "em": 0.14}, numeric_answer=0.35),
            ],
        ),
        NumericQuestion(
            id="num-exam-qml-barren-shots",
            prompt=BiText(
                es="Un ansatz sufre un Barren Plateau donde $\\operatorname{{Var}}(\\partial_\\theta \\langle H \\rangle) \\propto 2^{{-n}}$. Si escalas el circuito de $n_1 = {n1}$ qubits a $n_2 = {n2}$ qubits, ¿por qué factor deben multiplicarse los *shots* para mantener la misma relación señal-ruido del gradiente?",
                en="An ansatz exhibits a Barren Plateau where $\\operatorname{{Var}}(\\partial_\\theta \\langle H \\rangle) \\propto 2^{{-n}}$. Scaling from $n_1 = {n1}$ to $n_2 = {n2}$ qubits, by what factor must measurement shots multiply to preserve gradient SNR?",
            ),
            unit="x",
            numeric_answer=16.0,
            tolerance=0.1,
            formula_hint=BiText(
                es="La varianza cae por $2^{n_2 - n_1}$, exigiendo $2^{n_2 - n_1}$ veces más shots.",
                en="Variance shrinks by $2^{n_2 - n_1}$, demanding $2^{n_2 - n_1}$ times more shots.",
            ),
            explanation=BiText(
                es="Como la varianza de muestreo escala como $1/N_{\\text{shots}}$ y la señal como $2^{-n}$, mantener constante el cociente exige multiplicar shots por $2^{n_2 - n_1}$.",
                en="Because shot variance scales as $1/N_{\\text{shots}}$ while gradient variance decays as $2^{-n}$, shots must grow by $2^{n_2 - n_1}$.",
            ),
            misconception_tag="barren-plateau",
            variants=[
                NumericVariant(params={"n1": 4, "n2": 8}, numeric_answer=16.0),
                NumericVariant(params={"n1": 6, "n2": 12}, numeric_answer=64.0),
                NumericVariant(params={"n1": 5, "n2": 15}, numeric_answer=1024.0),
            ],
        ),
    ],
    "spec-qcvv": [
        NumericQuestion(
            id="num-exam-qcvv-rabi-angle",
            prompt=BiText(
                es="Un pulso resonante cuadrado tiene frecuencia de Rabi $f_R = {fr}\\,\\text{{MHz}}$ ($\\Omega = 2\\pi f_R$) durante un tiempo $t = {tns}\\,\\text{{ns}}$. ¿Cuál es el ángulo de rotación en Bloch $\\theta / \\pi$ (en múltiplos de $\\pi$)?",
                en="A resonant rectangular pulse has Rabi frequency $f_R = {fr}\\,\\text{{MHz}}$ ($\\Omega = 2\\pi f_R$) for duration $t = {tns}\\,\\text{{ns}}$. What is the Bloch rotation angle $\\theta / \\pi$ (in multiples of $\\pi$)?",
            ),
            unit="pi rad",
            numeric_answer=1.0,
            tolerance=0.01,
            formula_hint=BiText(
                es="$\\theta / \\pi = (2\\pi f_R t) / \\pi = 2 f_R t$",
                en="$\\theta / \\pi = (2\\pi f_R t) / \\pi = 2 f_R t$",
            ),
            explanation=BiText(
                es="Como $1\\,\\text{MHz}\\cdot\\text{ns} = 10^{-3}$, resulta $\\theta/\\pi = 2 \\cdot f_R(\\text{MHz}) \\cdot t(\\text{ns}) \\times 10^{-3}$.",
                en="With $1\\,\\text{MHz}\\cdot\\text{ns} = 10^{-3}$, we get $\\theta/\\pi = 2 \\cdot f_R(\\text{MHz}) \\cdot t(\\text{ns}) \\times 10^{-3}$.",
            ),
            variants=[
                NumericVariant(params={"fr": 20, "tns": 25}, numeric_answer=1.0),
                NumericVariant(params={"fr": 25, "tns": 10}, numeric_answer=0.5),
                NumericVariant(params={"fr": 15, "tns": 50}, numeric_answer=1.5),
            ],
        ),
        NumericQuestion(
            id="num-exam-qcvv-rb-epc",
            prompt=BiText(
                es="Un experimento de Randomized Benchmarking (RB) de 1 qubit ($d = 2$) ajusta un decaimiento exponencial $F(m) = A\\,\\alpha^m + B$ con $\\alpha = {alpha}$. Calcula el Error Per Clifford ($r = \\frac{{d-1}}{{d}}(1 - \\alpha)$).",
                en="A 1-qubit ($d = 2$) Randomized Benchmarking (RB) fit yields exponential decay $F(m) = A\\,\\alpha^m + B$ with $\\alpha = {alpha}$. Compute the Error Per Clifford ($r = \\frac{{d-1}}{{d}}(1 - \\alpha)$).",
            ),
            unit="",
            numeric_answer=0.002,
            tolerance=0.0002,
            formula_hint=BiText(
                es="Para $n=1$ ($d=2$), $r = (1 - \\alpha)/2$.",
                en="For $n=1$ ($d=2$), $r = (1 - \\alpha)/2$.",
            ),
            explanation=BiText(
                es="En 1 qubit $d=2$, así que $(d-1)/d = 1/2$ y $r = (1 - \\alpha)/2$.",
                en="For 1 qubit $d=2$, $(d-1)/d = 1/2$ so $r = (1 - \\alpha)/2$.",
            ),
            variants=[
                NumericVariant(params={"alpha": 0.996}, numeric_answer=0.002),
                NumericVariant(params={"alpha": 0.992}, numeric_answer=0.004),
                NumericVariant(params={"alpha": 0.984}, numeric_answer=0.008),
            ],
        ),
    ],
    "spec-qit-tn": [
        NumericQuestion(
            id="num-exam-qit-von-neumann",
            prompt=BiText(
                es="Una matriz de densidad diagonal de 1 qubit tiene espectro $\\{{ {lam}, {lam2} \\}}$. Calcula su entropía de von Neumann $S(\\rho) = -\\sum_i \\lambda_i \\log_2 \\lambda_i$ en bits.",
                en="A diagonal 1-qubit density matrix has spectrum $\\{{ {lam}, {lam2} \\}}$. Compute its von Neumann entropy $S(\\rho) = -\\sum_i \\lambda_i \\log_2 \\lambda_i$ in bits.",
            ),
            unit="bits",
            numeric_answer=1.0,
            tolerance=0.005,
            formula_hint=BiText(
                es="$S(\\rho) = -\\lambda \\log_2 \\lambda - (1-\\lambda)\\log_2(1-\\lambda)$",
                en="$S(\\rho) = -\\lambda \\log_2 \\lambda - (1-\\lambda)\\log_2(1-\\lambda)$",
            ),
            explanation=BiText(
                es="La entropía de von Neumann coincide con la entropía binaria de Shannon de los autovalores de $\\rho$.",
                en="Von Neumann entropy equals the binary Shannon entropy of the eigenvalues of $\\rho$.",
            ),
            variants=[
                NumericVariant(params={"lam": 0.5, "lam2": 0.5}, numeric_answer=1.0),
                NumericVariant(params={"lam": 0.25, "lam2": 0.75}, numeric_answer=0.811278),
                NumericVariant(params={"lam": 0.125, "lam2": 0.875}, numeric_answer=0.543564),
            ],
        ),
        NumericQuestion(
            id="num-exam-qit-helstrom",
            prompt=BiText(
                es="Dos estados cuánticos equiprobables $\\rho_0, \\rho_1$ tienen distancia de traza $D(\\rho_0, \\rho_1) = \\frac{{1}}{{2}}\\|\\rho_0 - \\rho_1\\|_1 = {dist}$. ¿Cuál es la probabilidad máxima óptima de discriminación de Helstrom?",
                en="Two equiprobable quantum states $\\rho_0, \\rho_1$ have trace distance $D(\\rho_0, \\rho_1) = \\frac{{1}}{{2}}\\|\\rho_0 - \\rho_1\\|_1 = {dist}$. What is the optimal Helstrom discrimination success probability?",
            ),
            unit="",
            numeric_answer=0.8536,
            tolerance=0.005,
            formula_hint=BiText(
                es="$P_{\\text{Helstrom}} = \\frac{1}{2}(1 + D(\\rho_0, \\rho_1))$",
                en="$P_{\\text{Helstrom}} = \\frac{1}{2}(1 + D(\\rho_0, \\rho_1))$",
            ),
            explanation=BiText(
                es="Por el teorema de Helstrom para estados equiprobables, ningún POVM supera $\\frac{1}{2}(1 + D)$.",
                en="By Helstrom's theorem for equiprobable states, no POVM exceeds $\\frac{1}{2}(1 + D)$.",
            ),
            variants=[
                NumericVariant(params={"dist": 0.7071}, numeric_answer=0.85355),
                NumericVariant(params={"dist": 0.5000}, numeric_answer=0.75),
                NumericVariant(params={"dist": 0.8000}, numeric_answer=0.90),
            ],
        ),
    ],
    "spec-ftqc-eng": [
        NumericQuestion(
            id="num-exam-ftqc-ross-selinger",
            prompt=BiText(
                es="Según la cota óptima de Ross-Selinger ($N_T \\approx 3 \\log_2(1/\\varepsilon)$), ¿cuántas puertas $T$ aproximadas requiere sintetizar 1 rotación continua $R_z(\\theta)$ hasta precisión $\\varepsilon = 2^{{-{b}}}$?",
                en="Under optimal Ross-Selinger synthesis ($N_T \\approx 3 \\log_2(1/\\varepsilon)$), roughly how many $T$ gates are needed to synthesize 1 continuous $R_z(\\theta)$ rotation to precision $\\varepsilon = 2^{{-{b}}}$?",
            ),
            unit="T-gates",
            numeric_answer=60.0,
            tolerance=1.0,
            formula_hint=BiText(
                es="$N_T \\approx 3 \\log_2(2^b) = 3b$",
                en="$N_T \\approx 3 \\log_2(2^b) = 3b$",
            ),
            explanation=BiText(
                es="Como $\\log_2(1/2^{-b}) = b$, la fórmula de Ross-Selinger entrega $3b$ puertas $T$.",
                en="Since $\\log_2(1/2^{-b}) = b$, Ross-Selinger scaling yields $3b$ $T$-gates.",
            ),
            variants=[
                NumericVariant(params={"b": 20}, numeric_answer=60.0),
                NumericVariant(params={"b": 32}, numeric_answer=96.0),
                NumericVariant(params={"b": 40}, numeric_answer=120.0),
            ],
        ),
        NumericQuestion(
            id="num-exam-ftqc-wall-clock",
            prompt=BiText(
                es="Un procesador FTQC con Surface Code a distancia $d = {d}$ ejecuta cada ronda de síndrome física en $t_{{\\text{{cycle}}}} = {t_us}\\,\\mu\\text{{s}}$. ¿Cuál es su frecuencia de reloj lógico $f_L = 1 / (d \\cdot t_{{\\text{{cycle}}}})$ en kHz?",
                en="An FTQC processor running Surface Code at distance $d = {d}$ completes one physical syndrome round in $t_{{\\text{{cycle}}}} = {t_us}\\,\\mu\\text{{s}}$. What is its logical clock rate $f_L = 1 / (d \\cdot t_{{\\text{{cycle}}}})$ in kHz?",
            ),
            unit="kHz",
            numeric_answer=40.0,
            tolerance=0.2,
            formula_hint=BiText(
                es="$t_L = d \\cdot t_{\\text{cycle}}(\\mu\\text{s}) \\implies f_L(\\text{kHz}) = 1000 / t_L(\\mu\\text{s})$",
                en="$t_L = d \\cdot t_{\\text{cycle}}(\\mu\\text{s}) \\implies f_L(\\text{kHz}) = 1000 / t_L(\\mu\\text{s})$",
            ),
            explanation=BiText(
                es="Un ciclo lógico tolerante a fallos exige $d$ rondas de extracción de síndrome, reduciendo la frecuencia en un factor $d$.",
                en="One fault-tolerant logical cycle requires $d$ syndrome extraction rounds, slowing the clock by factor $d$.",
            ),
            variants=[
                NumericVariant(params={"d": 25, "t_us": 1.0}, numeric_answer=40.0),
                NumericVariant(params={"d": 25, "t_us": 2.0}, numeric_answer=20.0),
                NumericVariant(params={"d": 15, "t_us": 1.0}, numeric_answer=1000.0 / 15.0),
            ],
        ),
    ],
}

_EXAMS_CACHE: dict[str, TrackExam] | None = None


def _select_conceptual_questions(track_id: str, max_count: int = 6) -> list[QuizQuestion]:
    tracks = {t.id: t for t in get_tracks()}
    track = tracks[track_id]
    two_tier: list[QuizQuestion] = []
    regular: list[QuizQuestion] = []
    seen: set[str] = set()
    for lesson in track.lessons:
        for q in lesson.quiz:
            if q.id in seen:
                continue
            seen.add(q.id)
            if q.tier2_prompt and q.tier2_options:
                two_tier.append(q)
            else:
                regular.append(q)
    chosen = (two_tier + regular)[:max_count]
    return chosen


def _select_coding_challenge_id(track_id: str) -> str:
    preferred_capstones = list_challenges(kind="capstone", track_id=track_id)
    if preferred_capstones:
        return preferred_capstones[0].id
    exercises = list_challenges(kind="exercise", track_id=track_id)
    if exercises:
        return exercises[-1].id
    raise ValueError(f"No coding challenge found for track '{track_id}'")


def _build_track_exams() -> dict[str, TrackExam]:
    exams: dict[str, TrackExam] = {}
    for track in get_tracks():
        quant = _QUANTITATIVE_BANK.get(track.id)
        if not quant or len(quant) < 2:
            raise ValueError(f"Track '{track.id}' missing quantitative exam questions")
        conceptual = _select_conceptual_questions(track.id, max_count=6)
        challenge_id = _select_coding_challenge_id(track.id)
        duration = 25 if track.category == "core" else 30
        exams[track.id] = TrackExam(
            id=f"exam-{track.id}",
            track_id=track.id,
            title=BiText(
                es=f"Examen Integrador: {track.title.es}",
                en=f"Summative Track Exam: {track.title.en}",
            ),
            description=BiText(
                es="Evaluación sumativa sin pistas ni acceso a soluciones: combina teoría conceptual Two-Tier, cálculo paramétrico cuantitativo y código verificable.",
                en="Closed-book summative assessment without hints or solutions: combines Two-Tier theory, parametric quantitative calculation, and live verified coding.",
            ),
            duration_minutes=duration,
            passing_score=75,
            conceptual_questions=conceptual,
            quantitative_problems=quant,
            coding_challenge_id=challenge_id,
        )
    return exams


def get_track_exams() -> list[TrackExam]:
    global _EXAMS_CACHE
    if _EXAMS_CACHE is None:
        _EXAMS_CACHE = _build_track_exams()
    return list(_EXAMS_CACHE.values())


def get_track_exam(track_id: str) -> TrackExam | None:
    global _EXAMS_CACHE
    if _EXAMS_CACHE is None:
        _EXAMS_CACHE = _build_track_exams()
    return _EXAMS_CACHE.get(track_id)


def _resolve_numeric_instance(
    q: NumericQuestion, idx: int, variant_seed: int
) -> tuple[BiText, float, BiText]:
    if not q.variants:
        return q.prompt, q.numeric_answer, q.explanation
    v_idx = (abs(int(variant_seed)) + idx) % len(q.variants)
    variant = q.variants[v_idx]
    params = variant.params or {}
    prompt_es = q.prompt.es.format(**params) if params else q.prompt.es
    prompt_en = q.prompt.en.format(**params) if params else q.prompt.en
    explanation = variant.explanation or q.explanation
    return BiText(es=prompt_es, en=prompt_en), float(variant.numeric_answer), explanation


def serialize_exam_summary(exam: TrackExam) -> dict[str, Any]:
    return {
        "id": exam.id,
        "track_id": exam.track_id,
        "title": exam.title.model_dump(),
        "description": exam.description.model_dump(),
        "duration_minutes": exam.duration_minutes,
        "passing_score": exam.passing_score,
        "conceptual_count": len(exam.conceptual_questions),
        "quantitative_count": len(exam.quantitative_problems),
        "coding_challenge_id": exam.coding_challenge_id,
    }


def serialize_exam_paper(exam: TrackExam, variant_seed: int = 0) -> dict[str, Any]:
    """Return exam paper WITHOUT leaking correct indices, numeric answers, hints, or solutions."""
    ch: CodingChallenge | None = get_challenge(exam.coding_challenge_id)
    if ch is None:
        raise ValueError(f"Unknown coding_challenge_id '{exam.coding_challenge_id}'")

    conceptual_items = []
    for q in exam.conceptual_questions:
        item: dict[str, Any] = {
            "id": q.id,
            "prompt": q.prompt.model_dump(),
            "options": [o.model_dump() for o in q.options],
            "has_tier2": bool(q.tier2_prompt and q.tier2_options),
        }
        if q.tier2_prompt and q.tier2_options:
            item["tier2_prompt"] = q.tier2_prompt.model_dump()
            item["tier2_options"] = [o.model_dump() for o in q.tier2_options]
        conceptual_items.append(item)

    quantitative_items = []
    for idx, nq in enumerate(exam.quantitative_problems):
        resolved_prompt, _, _ = _resolve_numeric_instance(nq, idx, variant_seed)
        quantitative_items.append(
            {
                "id": nq.id,
                "prompt": resolved_prompt.model_dump(),
                "unit": nq.unit,
                "tolerance": nq.tolerance,
            }
        )

    return {
        "id": exam.id,
        "track_id": exam.track_id,
        "title": exam.title.model_dump(),
        "description": exam.description.model_dump(),
        "duration_minutes": exam.duration_minutes,
        "passing_score": exam.passing_score,
        "variant_seed": abs(int(variant_seed)),
        "conceptual_questions": conceptual_items,
        "quantitative_problems": quantitative_items,
        "coding_task": {
            "id": ch.id,
            "kind": ch.kind,
            "difficulty": ch.difficulty,
            "estimated_minutes": ch.estimated_minutes,
            "title": ch.title.model_dump(),
            "prompt": ch.prompt.model_dump(),
            "milestones": [m.model_dump() for m in ch.milestones],
            "starter_code": ch.starter_code,
        },
    }


def evaluate_exam_non_coding(
    exam: TrackExam,
    variant_seed: int,
    conceptual_answers: dict[str, int],
    tier2_answers: dict[str, int],
    quantitative_answers: dict[str, float | None],
    grade_res: GradeResponse,
) -> dict[str, Any]:
    """Compute weighted summative exam score across conceptual (45%), quantitative (25%), and coding (30%)."""
    conceptual_results = []
    conceptual_correct = 0
    for q in exam.conceptual_questions:
        t1_chosen = conceptual_answers.get(q.id)
        t1_ok = t1_chosen is not None and t1_chosen == q.correct_index
        has_t2 = bool(q.tier2_prompt and q.tier2_options)
        t2_chosen = tier2_answers.get(q.id)
        t2_ok = True if not has_t2 else (t2_chosen is not None and t2_chosen == (q.tier2_correct_index or 0))
        ok = bool(t1_ok and t2_ok)
        if ok:
            conceptual_correct += 1
        conceptual_results.append(
            {
                "id": q.id,
                "passed": ok,
                "correct_index": q.correct_index,
                "tier2_correct_index": q.tier2_correct_index if has_t2 else None,
                "explanation": q.explanation.model_dump(),
                "tier2_explanation": q.tier2_explanation.model_dump() if q.tier2_explanation else None,
            }
        )

    quantitative_results = []
    quant_correct = 0
    for idx, nq in enumerate(exam.quantitative_problems):
        _, expected, explanation = _resolve_numeric_instance(nq, idx, variant_seed)
        submitted = quantitative_answers.get(nq.id)
        ok = False
        if submitted is not None:
            try:
                ok = abs(float(submitted) - expected) <= nq.tolerance
            except (TypeError, ValueError):
                ok = False
        if ok:
            quant_correct += 1
        quantitative_results.append(
            {
                "id": nq.id,
                "passed": ok,
                "submitted": submitted,
                "expected": round(expected, 6),
                "tolerance": nq.tolerance,
                "unit": nq.unit,
                "explanation": explanation.model_dump(),
            }
        )

    c_total = len(exam.conceptual_questions)
    q_total = len(exam.quantitative_problems)
    conceptual_score = round((conceptual_correct / c_total) * 100) if c_total else 100
    quantitative_score = round((quant_correct / q_total) * 100) if q_total else 100
    coding_score = (
        round((grade_res.passed_tests / grade_res.total_tests) * 100)
        if grade_res.total_tests > 0
        else (100 if grade_res.passed else 0)
    )

    overall_score = round(
        0.45 * conceptual_score + 0.25 * quantitative_score + 0.30 * coding_score
    )
    passed = overall_score >= exam.passing_score

    return {
        "exam_id": exam.id,
        "track_id": exam.track_id,
        "variant_seed": abs(int(variant_seed)),
        "passed": passed,
        "passing_score": exam.passing_score,
        "overall_score": overall_score,
        "conceptual_score": conceptual_score,
        "quantitative_score": quantitative_score,
        "coding_score": coding_score,
        "conceptual_results": conceptual_results,
        "quantitative_results": quantitative_results,
        "grade_response": grade_res.model_dump(),
    }
