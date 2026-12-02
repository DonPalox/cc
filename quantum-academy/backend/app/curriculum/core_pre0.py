"""Core Pre-Phase 0: Math & Scientific Python Ramp for QuantaAtlas."""

from app.curriculum.schema import (
    BiText,
    DerivationStep,
    FormalDerivation,
    LabMission,
    LabPreset,
    Lesson,
    LessonSection,
    NumericQuestion,
    NumericVariant,
    QuizQuestion,
    Reference,
    Track,
    WorkedExample,
)

CORE_PRE0_TRACK = Track(
    id="core-pre0",
    category="core",
    phase_order=-1,
    title=BiText(
        es="Pre-Fase 0 · Nivelación Matemática y Python Científico",
        en="Pre-Phase 0 · Math & Scientific Python Ramp",
    ),
    subtitle=BiText(
        es="Números complejos, fórmula de Euler, matrices 2×2 visuales y laboratorio práctico en NumPy desde cero",
        en="Complex numbers, Euler's formula, visual 2×2 matrices, and hands-on NumPy from scratch",
    ),
    description=BiText(
        es=(
            "Bienvenido a tu rampa de entrada sin requisitos previos de física ni mecánica cuántica. "
            "En tres lecciones autocontenidas construirás desde cero todo el lenguaje matemático y computacional que usan los algoritmos cuánticos: "
            "aritmética y geometría de números complejos en el plano de Argand, el significado visual de los vectores y matrices 2×2, "
            "y su traducción directa a código limpio y reproducible con Python y NumPy."
        ),
        en=(
            "Welcome to your zero-prerequisite ramp with no prior physics or quantum mechanics required. "
            "Across three self-contained lessons you will build from scratch the entire mathematical and computational toolkit used in quantum algorithms: "
            "complex arithmetic and geometry on the Argand plane, the visual meaning of 2×2 vectors and matrices, "
            "and their direct translation into clean, reproducible Python and NumPy code."
        ),
    ),
    badge="PRE-PHASE 0",
    color_token="cyan",
    prerequisites=[],
    lessons=[
        Lesson(
            id="pre0-complex-argand",
            track_id="core-pre0",
            order=1,
            title=BiText(
                es="Números Complejos, Plano de Argand y Fórmula de Euler",
                en="Complex Numbers, Argand Plane & Euler's Formula",
            ),
            summary=BiText(
                es="Por qué la probabilidad clásica no puede interferir, unidad imaginaria i² = -1, conjugado complejo, regla de Born |z|², coordenadas polares, fórmula de Euler y raíces de la unidad.",
                en="Why classical probability cannot interfere, imaginary unit i² = -1, complex conjugation, Born's rule |z|², polar coordinates, Euler's formula, and roots of unity.",
            ),
            difficulty="beginner",
            estimated_minutes=45,
            prerequisites=[],
            learning_objectives=[
                BiText(
                    es="Explicar por qué las probabilidades clásicas en [0, 1] nunca generan interferencia destructiva mientras que las amplitudes complejas con signo y fase sí pueden cancelarse antes de medir.",
                    en="Explain why classical probabilities in [0, 1] can never produce destructive interference whereas signed and complex amplitudes can cancel before measurement.",
                ),
                BiText(
                    es="Operar con números complejos en forma cartesiana z = a + bi, calcular el conjugado z* = a - bi y justificar por qué la regla de Born usa |z|² = z*z en lugar de z².",
                    en="Perform complex arithmetic in Cartesian form z = a + bi, compute the conjugate z* = a - bi, and justify why Born's rule uses |z|² = z*z instead of z².",
                ),
                BiText(
                    es="Convertir entre forma cartesiana y polar r·e^{iθ} en el plano de Argand, derivar la fórmula de Euler e^{iθ} = cos(θ) + i sin(θ) y rotar amplitudes mediante raíces de la unidad.",
                    en="Convert between Cartesian and polar form r·e^{iθ} on the Argand plane, derive Euler's formula e^{iθ} = cos(θ) + i sin(θ), and rotate amplitudes using roots of unity.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Por Qué la Probabilidad Clásica No Basta: Amplitudes e Interferencia",
                        en="1. Why Classical Probability Falls Short: Amplitudes & Interference",
                    ),
                    body=BiText(
                        es=(
                            "Si nunca has estudiado física cuántica, conviene empezar por una pregunta puramente práctica: "
                            "¿por qué un computador cuántico necesita un tipo de número distinto de las probabilidades cotidianas que van de $0$ a $1$? "
                            "Imagina un experimento de dos caminos posibles hacia un detector final. En la vida diaria, cuando analizas monedas, dados o cadenas de Markov clásicas, "
                            "cada ruta aporta una probabilidad $p_1 \\ge 0$ y $p_2 \\ge 0$. Si abres ambos caminos a la vez, la probabilidad total simplemente se suma: $p_{\\text{total}} = p_1 + p_2$. "
                            "Observa la consecuencia inevitable de que todas las probabilidades sean reales y no negativas: añadir un segundo camino **jamás puede reducir** la probabilidad de llegar al resultado. "
                            "Si la ruta superior aporta $0.5$ y la ruta inferior aporta $0.5$, su suma clásica siempre dará $1.0$, nunca $0.0$.\n\n"
                            "La naturaleza cuántica rompe esta barrera introduciendo **amplitudes** en lugar de probabilidades directas. "
                            "Una amplitud no es todavía una probabilidad observada: es una cantidad previa que posee magnitud y dirección (signo o ángulo de fase). "
                            "Cuando dos caminos cuánticos llegan al mismo estado final con amplitudes $z_1$ y $z_2$, las amplitudes **se suman primero**, antes de calcular ninguna probabilidad:\n\n"
                            "$$z_{\\text{total}} = z_1 + z_2, \\qquad P = |z_{\\text{total}}|^2 = |z_1 + z_2|^2$$\n\n"
                            "Solo si las amplitudes tienen signos opuestos o fases contrarias, como $+\\frac{1}{\\sqrt{2}}$ y $-\\frac{1}{\\sqrt{2}}$, su suma se anula ($z_{\\text{total}} = 0$) y produce probabilidad cero: **interferencia destructiva**. "
                            "Por el contrario, si apuntan en la misma dirección ($+\\frac{1}{\\sqrt{2}} + \\frac{1}{\\sqrt{2}} = \\sqrt{2}$), su módulo al cuadrado salta a $2$ (o al valor normalizado máximo): **interferencia constructiva**. "
                            "¿Bastaría con usar números reales con signo, positivos y negativos? Casi, pero los reales solo ofrecen dos direcciones opuestas ($+1$ y $-1$, ángulo $0^\\circ$ o $180^\\circ$). "
                            "Para poder rotar suavemente una amplitud de forma continua y reversible en cualquier ángulo del círculo, la física utiliza **números complejos** basados en la unidad imaginaria $i$, definida por la regla algebraica $i^2 = -1$.\n\n"
                            "Una analogía visual muy útil consiste en pensar en cada amplitud compleja como la **manecilla de un reloj** (una flecha que parte del origen). "
                            "Su longitud representa la intensidad de la contribución, y la hora a la que apunta representa su **fase**. "
                            "Cuando dos caminos cuánticos llegan al mismo detector, no sumas longitudes a ciegas: **pones una flecha a continuación de la otra** cabeza con cola. "
                            "Si dos flechas de igual longitud apuntan a las $12$ en punto y a las $6$ en punto ($180^\\circ$ de diferencia), regresas exactamente al origen y la probabilidad observada se anula por completo. "
                            "Si además necesitas girar una flecha $90^\\circ$ en lugar de $180^\\circ$ (por ejemplo, de las $12$ a las $3$), multiplicar por $i$ realiza exactamente ese cuarto de vuelta sin alterar la longitud. "
                            "Aplicar $i$ dos veces seguidas produce dos cuartos de vuelta ($180^\\circ$), devolviendo la flecha al sentido opuesto: esa es precisamente la geometría detrás de $i^2 = -1$."
                        ),
                        en=(
                            "If you have never studied quantum physics, the best starting point is a purely practical question: "
                            "why does a quantum computer need a different kind of number from everyday probabilities between $0$ and $1$? "
                            "Picture an experiment with two possible routes leading to the same detector. In everyday life, when analyzing coins, dice, or classical Markov chains, "
                            "each route contributes a probability $p_1 \\ge 0$ and $p_2 \\ge 0$. Opening both paths together simply adds their weights: $p_{\\text{total}} = p_1 + p_2$. "
                            "Notice the unavoidable consequence of forcing every weight to be real and non-negative: adding a second route **can never decrease** the chance of reaching an outcome. "
                            "If the upper route brings $0.5$ and the lower route brings $0.5$, their classical sum is always $1.0$, never $0.0$.\n\n"
                            "Quantum mechanics breaks this limitation by tracking **amplitudes** rather than raw probabilities. "
                            "An amplitude is not yet an observed probability: it is an underlying wave-like weight carrying both size and direction (sign or phase angle). "
                            "When two coherent paths arrive at the same final state with amplitudes $z_1$ and $z_2$, the amplitudes **add first**, before any probability is computed:\n\n"
                            "$$z_{\\text{total}} = z_1 + z_2, \\qquad P = |z_{\\text{total}}|^2 = |z_1 + z_2|^2$$\n\n"
                            "Whenever two amplitudes carry opposite signs or opposing phases, such as $+\\frac{1}{\\sqrt{2}}$ and $-\\frac{1}{\\sqrt{2}}$, their sum vanishes ($z_{\\text{total}} = 0$) and yields zero probability: **destructive interference**. "
                            "Conversely, when they point in the same direction, their sum reinforces into **constructive interference**. "
                            "Could we stop at signed real numbers? Almost, except real numbers only allow two opposing directions ($+1$ and $-1$, i.e., $0^\\circ$ or $180^\\circ$). "
                            "To rotate amplitudes smoothly and reversibly through any continuous angle around a circle, quantum theory uses **complex numbers** built around the imaginary unit $i$, defined by $i^2 = -1$.\n\n"
                            "A powerful mental picture is to imagine every complex amplitude as a **clock hand** (an arrow starting at the origin). "
                            "The length of the hand measures the strength of the path, while the angle it points to encodes its **phase**. "
                            "When two quantum routes reach the same detector, you do not blindly add their lengths: **you place the arrows tip-to-tail**. "
                            "If two equal-length hands point to 12 o'clock and 6 o'clock ($180^\\circ$ apart), tip-to-tail addition lands right back at zero, wiping out the final probability. "
                            "And if an operation needs to turn a hand by $90^\\circ$ instead of $180^\\circ$ (from 12 o'clock to 3 o'clock), multiplying by $i$ performs that exact quarter-turn without stretching or shrinking the arrow. "
                            "Applying $i$ twice performs two quarter-turns ($180^\\circ$), reversing direction completely: that is the exact geometry encoded by $i^2 = -1$."
                        ),
                    ),
                    equations=[
                        r"P_{\text{clásico}} = p_1 + p_2 \ge p_1 \quad \text{vs.} \quad P_{\text{cuántico}} = |z_1 + z_2|^2",
                        r"i^2 = -1, \qquad i^3 = -i, \qquad i^4 = 1",
                    ],
                    callout=BiText(
                        es="Idea clave de toda la serie: en computación cuántica primero se superponen y cancelan amplitudes complejas; las probabilidades reales aparecen únicamente al elevar al cuadrado el módulo al final.",
                        en="Core takeaway for the whole course: quantum computers first add and cancel complex amplitudes; real probabilities appear only when taking the squared modulus at the end.",
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-pre0-classical-vs-complex",
                        prompt=BiText(
                            es="Dos caminos llevan al mismo resultado con amplitudes z₁ = +0.5 y z₂ = -0.5. ¿Por qué la probabilidad final resulta 0 y no 0.5?",
                            en="Two paths lead to the same outcome with amplitudes z₁ = +0.5 and z₂ = -0.5. Why is the final probability 0 rather than 0.5?",
                        ),
                        options=[
                            BiText(
                                es="Porque la unidad imaginaria i anula automáticamente todas las contribuciones negativas durante cualquier cálculo de probabilidad",
                                en="Because the imaginary unit i automatically cancels all negative contributions during any probability calculation",
                            ),
                            BiText(
                                es="Porque las amplitudes se suman con su signo antes de elevar al cuadrado: |0.5 + (-0.5)|² = 0",
                                en="Because amplitudes are summed with their signs before squaring: |0.5 + (-0.5)|² = 0",
                            ),
                            BiText(
                                es="Porque las probabilidades clásicas reales también se cancelan entre sí cuando dos trayectorias convergen en el mismo detector final",
                                en="Because real classical probabilities also cancel each other whenever two trajectories converge on the same final detector",
                            ),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="En física cuántica sumamos primero las amplitudes (+0.5) + (-0.5) = 0 y solo después aplicamos la regla de Born |0|² = 0.",
                            en="In quantum mechanics we add amplitudes first (+0.5) + (-0.5) = 0 and only then apply Born's rule |0|² = 0.",
                        ),
                        misconception_tag="complex-modulus-square",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Aritmética Cartesiana, Conjugado Complejo y Regla de Born |z|²",
                        en="2. Cartesian Arithmetic, Complex Conjugation & the |z|² Born Rule",
                    ),
                    body=BiText(
                        es=(
                            "Un número complejo en **forma cartesiana** se escribe $z = a + bi$, donde $a = \\operatorname{Re}(z) \\in \\mathbb{R}$ es la **parte real** y $b = \\operatorname{Im}(z) \\in \\mathbb{R}$ es la **parte imaginaria** (observa que $b$ por sí solo es un número real; la unidad $i$ indica en qué eje vive). "
                            "Sumar o restar dos complejos consiste simplemente en operar por separado la parte real y la imaginaria, exactamente como si agruparas coordenadas $(a, b)$ en un plano:\n\n"
                            "$$(a + bi) + (c + di) = (a + c) + (b + d)i$$\n\n"
                            "La multiplicación sigue la propiedad distributiva ordinaria del álgebra, sustituyendo $i^2$ por $-1$ al final:\n\n"
                            "$$(a + bi)(c + di) = ac + adi + bci + bdi^2 = (ac - bd) + (ad + bc)i$$\n\n"
                            "El ingrediente más importante para la mecánica cuántica es el **complejo conjugado** $z^*$ (a veces escrito $\\bar{z}$), definido invirtiendo únicamente el signo de la parte imaginaria: $z^* = a - bi$. "
                            "Geométricamente, conjugar refleja el punto $(a, b)$ respecto al eje horizontal real. ¿Para qué sirve esta operación? Multiplica $z$ por su propio conjugado $z^*$:\n\n"
                            "$$z^* z = (a - bi)(a + bi) = a^2 + abi - abi - b^2 i^2 = a^2 + b^2 = |z|^2$$\n\n"
                            "Todos los términos con $i$ desaparecen de golpe y el resultado $a^2 + b^2$ es **siempre real y mayor o igual que cero** (solo vale $0$ cuando $a = b = 0$). "
                            "Por este motivo la **regla de Born** define la probabilidad asociada a la amplitud $z$ como $|z|^2 = z^* z$, y **nunca** como el cuadrado algebraico directo $z^2$. "
                            "Si probaras usar $z^2$ con $z = i$, obtendrías $i^2 = -1$ (una probabilidad negativa absurda); con $z = 1 + i$, obtendrías $(1+i)^2 = 2i$ (una probabilidad imaginaria sin sentido físico). "
                            "En cambio, $|i|^2 = (-i)(i) = +1$ y $|1+i|^2 = (1-i)(1+i) = 1 + 1 = 2$. Además, al expandir la interferencia $|z_1 + z_2|^2 = (z_1 + z_2)^*(z_1 + z_2) = |z_1|^2 + |z_2|^2 + 2\\operatorname{Re}(z_1^* z_2)$, el término cruzado $2\\operatorname{Re}(z_1^* z_2)$ puede tomar valores negativos y cancelar completamente $|z_1|^2 + |z_2|^2$.\n\n"
                            "Practiquemos un cálculo completo paso a paso para fijar la mecánica. Supón que $z = 2 + 3i$ y $w = 1 - 4i$. "
                            "Su suma es $(2 + 1) + (3 - 4)i = 3 - i$, y su producto vale $2(1) + 2(-4i) + 3i(1) + 3i(-4i) = 2 - 8i + 3i - 12i^2 = 2 - 5i + 12 = 14 - 5i$. "
                            "¿Y si necesitas dividir $z / w$? Multiplicamos numerador y denominador por el conjugado $w^* = 1 + 4i$ para volver real el denominador: "
                            "$\\frac{(2+3i)(1+4i)}{(1-4i)(1+4i)} = \\frac{2 + 8i + 3i - 12}{1^2 + 4^2} = \\frac{-10 + 11i}{17}$. "
                            "Por último, su módulo al cuadrado es $|z|^2 = 2^2 + 3^2 = 13$ y $|w|^2 = 1^2 + (-4)^2 = 17$; observa de paso la propiedad multiplicativa $|z w|^2 = |z|^2 |w|^2 = 13 \\cdot 17 = 221 = 14^2 + (-5)^2$."
                        ),
                        en=(
                            "A complex number in **Cartesian form** is written $z = a + bi$, where $a = \\operatorname{Re}(z) \\in \\mathbb{R}$ is its **real part** and $b = \\operatorname{Im}(z) \\in \\mathbb{R}$ is its **imaginary part** (note that $b$ itself is a real number; the symbol $i$ marks the perpendicular axis). "
                            "Adding or subtracting complex numbers works component by component, exactly like adding 2D coordinates $(a, b)$:\n\n"
                            "$$(a + bi) + (c + di) = (a + c) + (b + d)i$$\n\n"
                            "Multiplication uses standard algebraic distribution followed by replacing $i^2$ with $-1$:\n\n"
                            "$$(a + bi)(c + di) = ac + adi + bci + bdi^2 = (ac - bd) + (ad + bc)i$$\n\n"
                            "The single most important operation for quantum computing is **complex conjugation** $z^*$ (sometimes written $\\bar{z}$), obtained by flipping only the sign of the imaginary part: $z^* = a - bi$. "
                            "Geometrically, conjugation mirrors the point $(a, b)$ across the horizontal real axis. Why does this matter? Multiply $z$ by its own conjugate $z^*$:\n\n"
                            "$$z^* z = (a - bi)(a + bi) = a^2 + abi - abi - b^2 i^2 = a^2 + b^2 = |z|^2$$\n\n"
                            "Every $i$ term cancels cleanly, leaving $a^2 + b^2$, which is **guaranteed real and non-negative** (vanishing only if $a = b = 0$). "
                            "That is why **Born's rule** defines probability as $|z|^2 = z^* z$, and **never** as ordinary squaring $z^2$. "
                            "Testing $z^2$ on $z = i$ yields $i^2 = -1$ (an impossible negative probability), and on $z = 1 + i$ yields $(1+i)^2 = 2i$ (a meaningless imaginary probability). "
                            "By contrast, $|i|^2 = (-i)(i) = +1$ and $|1+i|^2 = (1-i)(1+i) = 2$. Furthermore, expanding $|z_1 + z_2|^2 = (z_1 + z_2)^*(z_1 + z_2) = |z_1|^2 + |z_2|^2 + 2\\operatorname{Re}(z_1^* z_2)$ exposes the cross-term $2\\operatorname{Re}(z_1^* z_2)$, which can swing negative and cancel $|z_1|^2 + |z_2|^2$ to zero.\n\n"
                            "Let us trace a concrete example by hand to lock in the mechanics. Take $z = 2 + 3i$ and $w = 1 - 4i$. "
                            "Their sum is $(2 + 1) + (3 - 4)i = 3 - i$, and their product is $2(1) + 2(-4i) + 3i(1) + 3i(-4i) = 2 - 8i + 3i - 12i^2 = 14 - 5i$. "
                            "Need to divide $z / w$? Multiply top and bottom by the conjugate $w^* = 1 + 4i$ to make the denominator real: "
                            "$\\frac{(2+3i)(1+4i)}{(1-4i)(1+4i)} = \\frac{2 + 8i + 3i - 12}{1^2 + 4^2} = \\frac{-10 + 11i}{17}$. "
                            "Finally, $|z|^2 = 2^2 + 3^2 = 13$ and $|w|^2 = 1^2 + (-4)^2 = 17$; notice how the product satisfies $|z w|^2 = |z|^2 |w|^2 = 13 \\cdot 17 = 221 = 14^2 + (-5)^2$."
                        ),
                    ),
                    equations=[
                        r"z = a + bi, \quad z^* = a - bi, \quad |z|^2 = z^* z = a^2 + b^2 \ge 0",
                        r"|z_1 + z_2|^2 = |z_1|^2 + |z_2|^2 + 2\operatorname{Re}(z_1^* z_2)",
                    ],
                    code_example=(
                        "import math\n\n"
                        "z = (1 + 1j) / math.sqrt(2)\n"
                        "print('z =', z, '| z* =', z.conjugate())\n"
                        "print('Born |z|^2 via abs(z)**2:', round(abs(z) ** 2, 6))\n"
                        "print('Born z*z:', round((z.conjugate() * z).real, 6))\n"
                        "print('Wrong ordinary z**2:', z ** 2)\n\n"
                        "z1 = 0.5 + 0.5j\n"
                        "z2 = -0.5 - 0.5j\n"
                        "p_sum = abs(z1) ** 2 + abs(z2) ** 2\n"
                        "cross = 2 * (z1.conjugate() * z2).real\n"
                        "print(f'|z1|^2 + |z2|^2 = {p_sum:.2f}, cross-term = {cross:.2f}, |z1+z2|^2 = {abs(z1 + z2)**2:.2f}')\n"
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-pre0-conjugate-norm",
                        prompt=BiText(
                            es="Para la amplitud z = (3 - 4i) / 5, ¿qué cálculo produce correctamente su probabilidad de Born?",
                            en="For the amplitude z = (3 - 4i) / 5, which calculation correctly yields its Born probability?",
                        ),
                        options=[
                            BiText(
                                es="Calcular z² = (9 - 16 - 24i) / 25 = (-7 - 24i) / 25 directamente elevando al cuadrado el complejo",
                                en="Computing z² = (9 - 16 - 24i) / 25 = (-7 - 24i) / 25 by directly squaring the complex number",
                            ),
                            BiText(
                                es="Sumar simplemente parte real e imaginaria sin conjugar: (3 - 4) / 5 = -0.20",
                                en="Simply adding the real and imaginary parts without conjugation: (3 - 4) / 5 = -0.20",
                            ),
                            BiText(
                                es="Multiplicar por su conjugado z*·z = (3² + 4²) / 25 = 1.0",
                                en="Multiplying by its conjugate z*·z = (3² + 4²) / 25 = 1.0",
                            ),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="El conjugado es z* = (3 + 4i)/5, de modo que |z|² = z*z = (9 + 16)/25 = 1.0.",
                            en="The conjugate is z* = (3 + 4i)/5, so |z|² = z*z = (9 + 16)/25 = 1.0.",
                        ),
                        misconception_tag="bra-conjugation",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Coordenadas Polares en el Plano de Argand y Fórmula de Euler",
                        en="3. Polar Coordinates on the Argand Plane & Euler's Formula",
                    ),
                    body=BiText(
                        es=(
                            "Si representamos la parte real $a$ en el eje horizontal y la parte imaginaria $b$ en el eje vertical, obtenemos el **plano complejo o plano de Argand**. "
                            "Cualquier punto $(a, b)$ distinto del origen puede describirse no solo por sus coordenadas rectangulares, sino también por su **distancia al origen** $r$ (el módulo) y su **ángulo** $\\theta$ medido en radianes en sentido antihorario desde el eje real positivo (la fase o argumento):\n\n"
                            "$$r = |z| = \\sqrt{a^2 + b^2}, \\qquad \\theta = \\operatorname{atan2}(b, a), \\qquad a = r\\cos\\theta, \\quad b = r\\sin\\theta$$\n\n"
                            "Usar la función de dos argumentos $\\operatorname{atan2}(b, a)$ es crucial en programación y matemáticas aplicadas porque distingue los cuatro cuadrantes (por ejemplo, $-1 - i$ está en $-3\\pi/4$, no en $\\pi/4$ como devolvería $\\arctan(b/a) = \\arctan(1)$). "
                            "Al reemplazar $a$ y $b$ en $z = a + bi$ aparece $z = r(\\cos\\theta + i\\sin\\theta)$. "
                            "Aquí surge una de las fórmulas más bellas y útiles de toda la ciencia, la **fórmula de Euler**:\n\n"
                            "$$e^{i\\theta} = \\cos\\theta + i\\sin\\theta$$\n\n"
                            "Gracias a Euler, todo número complejo se compacta en **forma polar exponencial** $z = r e^{i\\theta}$. "
                            "Además, el conjugado se vuelve inmediato: invertir el ángulo $\\theta \\mapsto -\\theta$ refleja el punto respecto al eje real, dando $(r e^{i\\theta})^* = r e^{-i\\theta}$. "
                            "Cuando $\\theta = \\pi$ radianes ($180^\\circ$), obtenemos la célebre identidad de Euler $e^{i\\pi} = -1$, exactamente el giro de media vuelta que invierte el signo de una amplitud cuántica.\n\n"
                            "Para dominar los cuadrantes con soltura, conviene comprobar cuatro puntos de referencia sobre el círculo de radio $\\sqrt{2}$: "
                            "$1 + i$ está en el cuadrante I ($45^\\circ$, $\\theta = +\\pi/4$); $-1 + i$ está en el cuadrante II ($135^\\circ$, $\\theta = +3\\pi/4$); "
                            "$-1 - i$ está en el cuadrante III ($-135^\\circ$, $\\theta = -3\\pi/4$ o $+5\\pi/4$); y $1 - i$ está en el cuadrante IV ($-45^\\circ$, $\\theta = -\\pi/4$). "
                            "Observa que todos los ángulos son periódicos cada $2\\pi$: sumar $2\\pi$ da exactamente una vuelta completa y devuelve al mismo punto complejo, porque $e^{i(\\theta + 2\\pi)} = e^{i\\theta} e^{2\\pi i} = e^{i\\theta} \\cdot 1$."
                        ),
                        en=(
                            "Plotting the real part $a$ along the horizontal axis and the imaginary part $b$ along the vertical axis produces the **complex plane or Argand plane**. "
                            "Any nonzero point $(a, b)$ can be specified not only by rectangular coordinates, but equally well by its **distance from the origin** $r$ (modulus) and **angle** $\\theta$ measured counterclockwise in radians from the positive real axis (phase or argument):\n\n"
                            "$$r = |z| = \\sqrt{a^2 + b^2}, \\qquad \\theta = \\operatorname{atan2}(b, a), \\qquad a = r\\cos\\theta, \\quad b = r\\sin\\theta$$\n\n"
                            "Using two-argument $\\operatorname{atan2}(b, a)$ is essential in both math and code because it distinguishes all four quadrants (for instance, $-1 - i$ sits at $-3\\pi/4$, whereas $\\arctan((-1)/(-1)) = \\arctan(1)$ would falsely report $\\pi/4$). "
                            "Substituting $a$ and $b$ into $z = a + bi$ yields $z = r(\\cos\\theta + i\\sin\\theta)$. "
                            "At this exact bridge stands **Euler's formula**:\n\n"
                            "$$e^{i\\theta} = \\cos\\theta + i\\sin\\theta$$\n\n"
                            "With Euler's identity, every complex number collapses into compact **polar exponential form** $z = r e^{i\\theta}$. "
                            "Conjugation becomes effortless as well: flipping the angle $\\theta \\mapsto -\\theta$ mirrors across the real axis, giving $(r e^{i\\theta})^* = r e^{-i\\theta}$. "
                            "At $\\theta = \\pi$ radians ($180^\\circ$), we recover $e^{i\\pi} = -1$, precisely the half-turn phase flip that reverses the sign of a quantum amplitude.\n\n"
                            "To build instant fluency across all four quadrants, check the four corners on the circle of radius $\\sqrt{2}$: "
                            "$1 + i$ lies in quadrant I ($45^\\circ$, $\\theta = +\\pi/4$); $-1 + i$ lies in quadrant II ($135^\\circ$, $\\theta = +3\\pi/4$); "
                            "$-1 - i$ lies in quadrant III ($-135^\\circ$, $\\theta = -3\\pi/4$ or $+5\\pi/4$); and $1 - i$ lies in quadrant IV ($-45^\\circ$, $\\theta = -\\pi/4$). "
                            "Notice that angles wrap around every $2\\pi$: adding $2\\pi$ completes one full revolution and lands back on the exact same complex number, since $e^{i(\\theta + 2\\pi)} = e^{i\\theta} e^{2\\pi i} = e^{i\\theta}$."
                        ),
                    ),
                    equations=[
                        r"z = r(\cos\theta + i\sin\theta) = r e^{i\theta}, \qquad z^* = r e^{-i\theta}",
                        r"e^{i\pi} + 1 = 0, \qquad e^{i\pi/2} = i, \qquad e^{-i\pi/2} = -i",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Fórmula de Euler por Serie de Maclaurin y Movimiento Circular",
                            en="Formal Derivation · Euler's Formula via Maclaurin Series & Circular Motion",
                        ),
                        summary=BiText(
                            es="Dos caminos complementarios: expansión algebraica de potencias de iθ y la interpretación geométrica de d/dθ (e^{iθ}) = i e^{iθ} como rotación a velocidad unitaria.",
                            en="Two complementary routes: power-series expansion of iθ and the geometric view of d/dθ (e^{iθ}) = i e^{iθ} as unit-speed circular rotation.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Serie de Maclaurin de la exponencial", en="Step 1 · Exponential Maclaurin series"),
                                explanation=BiText(
                                    es="Partimos de la serie convergente en todo ℂ de e^w y sustituimos w = iθ.",
                                    en="Start from the everywhere-convergent series for e^w and substitute w = iθ.",
                                ),
                                equation=r"e^{i\theta} = \sum_{n=0}^{\infty} \frac{(i\theta)^n}{n!} = 1 + i\theta + \frac{i^2\theta^2}{2!} + \frac{i^3\theta^3}{3!} + \frac{i^4\theta^4}{4!} + \frac{i^5\theta^5}{5!} + \cdots",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Periodicidad de las potencias de i", en="Step 2 · Cyclicity of powers of i"),
                                explanation=BiText(
                                    es="Usando i² = -1, i³ = -i, i⁴ = 1, separamos los términos de grado par (reales) de los términos de grado impar (imaginarios).",
                                    en="Using i² = -1, i³ = -i, i⁴ = 1, group even-degree (real) terms separately from odd-degree (imaginary) terms.",
                                ),
                                equation=r"e^{i\theta} = \left(1 - \frac{\theta^2}{2!} + \frac{\theta^4}{4!} - \cdots\right) + i\left(\theta - \frac{\theta^3}{3!} + \frac{\theta^5}{5!} - \cdots\right)",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Identificación de cos(θ) y sin(θ)", en="Step 3 · Recognizing cos(θ) and sin(θ)"),
                                explanation=BiText(
                                    es="Las dos series agrupadas coinciden exactamente con las expansiones de Maclaurin de coseno y seno en radianes.",
                                    en="The two grouped series are identically the Maclaurin expansions of cosine and sine in radians.",
                                ),
                                equation=r"e^{i\theta} = \cos\theta + i\sin\theta",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 4 · Confirmación geométrica vía derivada perpendicular", en="Step 4 · Geometric confirmation via perpendicular velocity"),
                                explanation=BiText(
                                    es="Para f(θ) = e^{iθ}, su velocidad f'(θ) = i·f(θ) gira el vector posición 90° en sentido antihorario con módulo constante |f(θ)| = 1, trazando el círculo unitario desde f(0) = 1.",
                                    en="For f(θ) = e^{iθ}, its velocity f'(θ) = i·f(θ) rotates position 90° counterclockwise at constant unit speed |f(θ)| = 1, tracing the unit circle from f(0) = 1.",
                                ),
                                equation=r"\frac{d}{d\theta}(\cos\theta + i\sin\theta) = -\sin\theta + i\cos\theta = i(\cos\theta + i\sin\theta)",
                            ),
                        ],
                        takeaway=BiText(
                            es="La exponencial imaginaria e^{iθ} convierte la trigonometría de rotaciones en simple álgebra exponencial: girar un ángulo φ equivale a multiplicar por e^{iφ}.",
                            en="The imaginary exponential e^{iθ} turns rotation trigonometry into simple exponent algebra: rotating by angle φ is multiplication by e^{iφ}.",
                        ),
                    ),
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Producto de Amplitudes en Forma Cartesiana y Polar",
                            en="Worked Example · Multiplying Amplitudes in Cartesian & Polar Form",
                        ),
                        problem=BiText(
                            es="Dados $z = -1 + \\sqrt{3}i$ y $w = \\frac{1}{\\sqrt{2}}(1 + i)$, exprésalos en forma polar $r e^{i\\theta}$, calcula el producto $z \\cdot w$ sumando ángulos y verifica que coincide con el producto cartesiano.",
                            en="Given $z = -1 + \\sqrt{3}i$ and $w = \\frac{1}{\\sqrt{2}}(1 + i)$, write both in polar form $r e^{i\\theta}$, compute $z \\cdot w$ by adding angles, and verify agreement with Cartesian multiplication.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Forma polar de z en el segundo cuadrante", en="Step 1 · Polar form of z in quadrant II"),
                                explanation=BiText(
                                    es="Calculamos r_z = √((-1)² + (√3)²) = √4 = 2. Como a < 0 y b > 0, θ_z = atan2(√3, -1) = 2π/3 (120°).",
                                    en="Compute r_z = √((-1)² + (√3)²) = √4 = 2. Since a < 0 and b > 0, θ_z = atan2(√3, -1) = 2π/3 (120°).",
                                ),
                                equation=r"z = 2 e^{i 2\pi / 3}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Forma polar de w sobre el círculo unitario", en="Step 2 · Polar form of w on the unit circle"),
                                explanation=BiText(
                                    es="Para w, r_w = √(1/2 + 1/2) = 1 y θ_w = atan2(1/√2, 1/√2) = π/4 (45°).",
                                    en="For w, r_w = √(1/2 + 1/2) = 1 and θ_w = atan2(1/√2, 1/√2) = π/4 (45°).",
                                ),
                                equation=r"w = 1 \cdot e^{i \pi / 4}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Producto polar: módulos se multiplican, ángulos se suman", en="Step 3 · Polar product: magnitudes multiply, angles add"),
                                explanation=BiText(
                                    es="Multiplicamos 2 · 1 = 2 y sumamos 2π/3 + π/4 = 11π/12 (165°). En cartesiano obtenemos la misma expresión exacta.",
                                    en="Multiply 2 · 1 = 2 and add 2π/3 + π/4 = 11π/12 (165°). Expanding Cartesian form matches identically.",
                                ),
                                equation=r"z \cdot w = 2 e^{i 11\pi / 12} = \frac{-(1 + \sqrt{3}) + (\sqrt{3} - 1)i}{\sqrt{2}}",
                            ),
                        ],
                        result=BiText(
                            es="El producto tiene módulo $2$ y fase $11\\pi/12$, y su parte real e imaginaria coinciden exactamente con el cálculo cartesiano $(-1 + \\sqrt{3}i)(1+i)/\\sqrt{2}$.",
                            en="The product has modulus $2$ and phase $11\\pi/12$, matching Cartesian expansion $(-1 + \\sqrt{3}i)(1+i)/\\sqrt{2}$ identically.",
                        ),
                        verification_code=(
                            "import cmath\n"
                            "import math\n\n"
                            "z = -1.0 + math.sqrt(3.0) * 1j\n"
                            "w = (1.0 + 1j) / math.sqrt(2.0)\n"
                            "r_z, theta_z = cmath.polar(z)\n"
                            "r_w, theta_w = cmath.polar(w)\n"
                            "prod_cart = z * w\n"
                            "prod_polar = (r_z * r_w) * cmath.exp(1j * (theta_z + theta_w))\n"
                            "assert abs(prod_cart - prod_polar) < 1e-12\n"
                            "expected_angle = 11.0 * math.pi / 12.0\n"
                            "assert abs(cmath.phase(prod_cart) - expected_angle) < 1e-12\n"
                            "print(f'Polar match ok: r={abs(prod_cart):.4f}, theta/pi={cmath.phase(prod_cart)/math.pi:.4f}')\n"
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Rotaciones de Fase, Invariancia de Norma y Raíces de la Unidad",
                        en="4. Phase Rotations, Norm Preservation & Roots of Unity",
                    ),
                    body=BiText(
                        es=(
                            "Ahora que conocemos la forma polar $z = r e^{i\\theta}$, multiplicar cualquier número complejo $z$ por un factor de fase puro $e^{i\\phi}$ revela una propiedad geométrica extraordinaria:\n\n"
                            "$$e^{i\\phi} \\cdot z = e^{i\\phi} (r e^{i\\theta}) = r e^{i(\\theta + \\phi)}$$\n\n"
                            "El radio $r$ **no cambia** en absoluto ($|e^{i\\phi} z| = |e^{i\\phi}|\\,|z| = 1 \\cdot |z| = |z|$); únicamente gira el ángulo en sentido antihorario una cantidad $\\phi$. "
                            "Esta simple observación explica dos conceptos esenciales que verás durante toda tu carrera en computación cuántica:\n"
                            "1. **Fase global frente a fase relativa**: si multiplicas **todas** las amplitudes de un sistema por el mismo factor $e^{i\\gamma}$, las probabilidades de medición $|e^{i\\gamma} z_k|^2 = |z_k|^2$ permanecen idénticas; la fase global es físicamente invisible. "
                            "Sin embargo, si rotas **solo una** de dos ramas en interferencia ($z_1 + e^{i\\phi} z_2$), cambias el ángulo relativo entre ellas y controlas la probabilidad final $|z_1 + e^{i\\phi} z_2|^2$ de $0$ a su máximo.\n\n"
                            "2. **Raíces $N$-ésimas de la unidad**: son las $N$ soluciones complejas de la ecuación $z^N = 1$, distribuidas en vértices equidistantes sobre el círculo unitario:\n\n"
                            "$$\\omega_N^k = e^{2\\pi i k / N}, \\qquad k = 0, 1, \\dots, N-1$$\n\n"
                            "Para $N=4$, las raíces son $1, i, -1, -i$ (pasos de $90^\\circ$). Como estos vectores forman un polígono regular centrado en el origen, su suma vectorial completa se anula exactamente para todo $N \\ge 2$: $\\sum_{k=0}^{N-1} \\omega_N^k = 0$. "
                            "Esta cancelación simétrica perfecta es el motor matemático de la **Transformada de Fourier Cuántica (QFT)** y de la amplificación de amplitudes en algoritmos cuánticos.\n\n"
                            "Podemos probar esta cancelación en dos líneas sin invocar geometría: la serie geométrica finita $\\sum_{k=0}^{N-1} \\omega_N^k$ vale $\\frac{1 - \\omega_N^N}{1 - \\omega_N}$. "
                            "Como $\\omega_N \\neq 1$ para $N \\ge 2$ y por definición $\\omega_N^N = e^{2\\pi i} = 1$, el numerador se vuelve $1 - 1 = 0$ automáticamente. "
                            "En computación cuántica, las **puertas de fase** más frecuentes corresponden precisamente a potencias de estas raíces: la puerta $Z$ aplica $\\omega_2^1 = -1$ sobre $|1\\rangle$, la puerta $S$ aplica $\\omega_4^1 = i = e^{i\\pi/2}$, y la puerta $T$ aplica $\\omega_8^1 = e^{i\\pi/4} = \\frac{1+i}{\\sqrt{2}}$."
                        ),
                        en=(
                            "Armed with polar form $z = r e^{i\\theta}$, multiplying any complex number $z$ by a pure phase factor $e^{i\\phi}$ reveals an extraordinary geometric property:\n\n"
                            "$$e^{i\\phi} \\cdot z = e^{i\\phi} (r e^{i\\theta}) = r e^{i(\\theta + \\phi)}$$\n\n"
                            "The radius $r$ **does not change** at all ($|e^{i\\phi} z| = |e^{i\\phi}|\\,|z| = 1 \\cdot |z| = |z|$); only the angle rotates counterclockwise by $\\phi$. "
                            "This single fact explains two foundational principles you will rely on throughout quantum computing:\n"
                            "1. **Global phase vs. relative phase**: multiplying **every** amplitude in a system by the same phase $e^{i\\gamma}$ leaves all measurement probabilities $|e^{i\\gamma} z_k|^2 = |z_k|^2$ unchanged, making global phase unobservable. "
                            "Rotating **just one** of two interfering branches ($z_1 + e^{i\\phi} z_2$), however, alters their relative angle and continuously steers $|z_1 + e^{i\\phi} z_2|^2$ between destructive cancellation and constructive reinforcement.\n\n"
                            "2. **$N$-th roots of unity**: these are the $N$ complex solutions to $z^N = 1$, spaced uniformly as vertices around the unit circle:\n\n"
                            "$$\\omega_N^k = e^{2\\pi i k / N}, \\qquad k = 0, 1, \\dots, N-1$$\n\n"
                            "For $N=4$, the roots are $1, i, -1, -i$ (steps of $90^\\circ$). Because these vectors form a regular polygon centered at the origin, their full vector sum cancels cleanly to zero for every $N \\ge 2$: $\\sum_{k=0}^{N-1} \\omega_N^k = 0$. "
                            "This exact symmetric cancellation powers the **Quantum Fourier Transform (QFT)** and interference-based quantum speedups.\n\n"
                            "You can verify this cancellation algebraically in two lines: the finite geometric sum $\\sum_{k=0}^{N-1} \\omega_N^k$ equals $\\frac{1 - \\omega_N^N}{1 - \\omega_N}$. "
                            "Because $\\omega_N \\neq 1$ for $N \\ge 2$ while $\\omega_N^N = e^{2\\pi i} = 1$, the numerator vanishes identically ($1 - 1 = 0$). "
                            "In quantum circuits, standard **phase gates** are literally powers of these roots of unity: the $Z$ gate applies $\\omega_2^1 = -1$ to $|1\\rangle$, the $S$ gate applies $\\omega_4^1 = i = e^{i\\pi/2}$, and the $T$ gate applies $\\omega_8^1 = e^{i\\pi/4} = \\frac{1+i}{\\sqrt{2}}$."
                        ),
                    ),
                    equations=[
                        r"|e^{i\phi} z| = |e^{i\phi}| \cdot |z| = |z|, \qquad \sum_{k=0}^{N-1} e^{2\pi i k / N} = 0 \;\; (N \ge 2)",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-pre0-euler-rotation",
                        prompt=BiText(
                            es="¿Qué ocurre geométricamente en el plano de Argand al multiplicar z = 3 e^{iπ/6} por el factor de fase e^{iπ/2}?",
                            en="What happens geometrically on the Argand plane when multiplying z = 3 e^{iπ/6} by the phase factor e^{iπ/2}?",
                        ),
                        options=[
                            BiText(
                                es="Mantiene el radio 3 y rota +90° (π/2 rad) hasta el ángulo 2π/3",
                                en="Keeps radius 3 unchanged and rotates +90° (π/2 rad) to angle 2π/3",
                            ),
                            BiText(
                                es="Aumenta el módulo de 3 a 3·π/2 manteniendo invariante el ángulo original π/6 sobre el mismo rayo",
                                en="Scales the modulus from 3 to 3·π/2 while leaving the original angle π/6 fixed along the same ray",
                            ),
                            BiText(
                                es="Refleja el punto respecto al eje imaginario vertical y reduce su distancia al origen a la mitad",
                                en="Reflects the point across the vertical imaginary axis and shrinks its distance from the origin by half",
                            ),
                        ],
                        correct_index=0,
                        explanation=BiText(
                            es="Multiplicar por e^{iπ/2} = i suma π/2 al ángulo (π/6 + π/2 = 2π/3) sin modificar el módulo |e^{iπ/2}| = 1.",
                            en="Multiplying by e^{iπ/2} = i adds π/2 to the phase (π/6 + π/2 = 2π/3) while preserving modulus |e^{iπ/2}| = 1.",
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="linear_algebra",
                preset_id="pauli_y_complex",
                title=BiText(
                    es="Lab de Vectores Complejos y Ortogonalidad en Argand",
                    en="Complex Vectors & Argand Orthogonality Lab",
                ),
                instructions=BiText(
                    es="Explora el preset complejo |v1⟩ = (1, i)/√2 y |v2⟩ = (1, -i)/√2 en el laboratorio de álgebra lineal. Modifica las partes imaginarias para comprobar cómo cambia su norma y cuándo su producto interno conjugado se anula exactamente.",
                    en="Explore the complex preset |v1⟩ = (1, i)/√2 and |v2⟩ = (1, -i)/√2 in the linear algebra lab. Edit imaginary entries to watch how norms behave and when the conjugated inner product vanishes.",
                ),
                missions=[
                    LabMission(
                        id="mis-pre0-complex-ortho",
                        title=BiText(
                            es="Misión · Confirma ortogonalidad compleja ⟨v1|v2⟩ = 0",
                            en="Mission · Confirm Complex Orthogonality ⟨v1|v2⟩ = 0",
                        ),
                        poe_predict_prompt=BiText(
                            es="Si |v1⟩ = (1, i)/√2 y |v2⟩ = (1, -i)/√2, al conjugar |v1⟩ para formar el bra ⟨v1| = (1, -i)/√2, ¿cuánto valdrá el solapamiento ⟨v1|v2⟩?",
                            en="Given |v1⟩ = (1, i)/√2 and |v2⟩ = (1, -i)/√2, after conjugating |v1⟩ into ⟨v1| = (1, -i)/√2, what is the overlap ⟨v1|v2⟩?",
                        ),
                        poe_predict_options=[
                            BiText(
                                es="1.0 (si se omite conjugar i a -i en la primera entrada)",
                                en="1.0 (if one forgets to conjugate i to -i in the left vector)",
                            ),
                            BiText(
                                es="0.0 (porque 1·1 + (-i)·(-i) = 1 + i² = 1 - 1 = 0)",
                                en="0.0 (because 1·1 + (-i)·(-i) = 1 + i² = 1 - 1 = 0)",
                            ),
                            BiText(
                                es="2i (el producto interno entre complejos siempre es imaginario puro)",
                                en="2i (the inner product of complex vectors is always pure imaginary)",
                            ),
                        ],
                        poe_predict_correct=1,
                        goal=BiText(
                            es="Carga el preset 'Pauli-Y y Estados Complejos' y ejecuta el análisis vectorial para verificar que ⟨v1|v2⟩ = 0 con solapamiento inferior a 10⁻⁴.",
                            en="Load the 'Pauli-Y & Complex |+i⟩, |−i⟩' preset and run the vector analysis to verify ⟨v1|v2⟩ = 0 with overlap below 10⁻⁴.",
                        ),
                        verify_kind="linalg_check",
                        verify_params={"require_orthogonal": True, "max_overlap": 1e-4},
                        explain_prompt=BiText(
                            es="La conjugación invierte +i a -i en el vector izquierdo; sin ese paso jamás detectaríamos que |+i⟩ y |-i⟩ son perpendiculares en ℂ².",
                            en="Complex conjugation flips +i to -i in the left vector; without it, we would miss that |+i⟩ and |-i⟩ are perpendicular in ℂ².",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-pre0-born-z2",
                    prompt=BiText(
                        es="Un estado cuántico asigna la amplitud compleja z = (1 + i)/2 al resultado |1⟩. ¿Cuál es la probabilidad de observar |1⟩?",
                        en="A quantum state assigns complex amplitude z = (1 + i)/2 to outcome |1⟩. What is the probability of observing |1⟩?",
                    ),
                    options=[
                        BiText(
                            es="0.5i (resultado de elevar directamente z² = 2i / 4 en el plano complejo)",
                            en="0.5i (obtained by directly squaring z² = 2i / 4 in the complex plane)",
                        ),
                        BiText(
                            es="0.25 (tomando únicamente el cuadrado de la componente real 1/2)",
                            en="0.25 (squaring only the real component 1/2 while dropping i)",
                        ),
                        BiText(
                            es="0.50 (módulo al cuadrado |z|² = z*·z = (1² + 1²) / 4)",
                            en="0.50 (squared modulus |z|² = z*·z = (1² + 1²) / 4)",
                        ),
                        BiText(
                            es="1.00 (suma aritmética directa de partes real e imaginaria)",
                            en="1.00 (direct arithmetic sum of real and imaginary parts)",
                        ),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="La regla de Born evalúa |z|² = ((1-i)/2)((1+i)/2) = (1+1)/4 = 0.50.",
                        en="Born's rule computes |z|² = ((1-i)/2)((1+i)/2) = (1+1)/4 = 0.50.",
                    ),
                    misconception_tag="complex-modulus-square",
                    tier2_prompt=BiText(
                        es="Nivel 2 · ¿Por qué la física cuántica exige |z|² = z*z en vez de z² para convertir amplitudes en probabilidades?",
                        en="Tier 2 · Why does quantum mechanics require |z|² = z*z instead of z² when converting amplitudes to probabilities?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque z² puede ser negativo o no real (como i² = -1), mientras z*z = a² + b² ≥ 0 siempre",
                            en="Because z² can be negative or non-real (like i² = -1), whereas z*z = a² + b² ≥ 0 always",
                        ),
                        BiText(
                            es="Porque elevar z al cuadrado sin conjugar duplica siempre el valor del módulo y rompe la normalización",
                            en="Because squaring z without conjugating always doubles the modulus and breaks normalization",
                        ),
                        BiText(
                            es="Porque las probabilidades cuánticas únicamente existen cuando la parte imaginaria de la amplitud es nula",
                            en="Because quantum probabilities only exist when the imaginary part of the amplitude equals zero",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="Multiplicar por el conjugado z* = a - bi cancela toda parte imaginaria y garantiza probabilidades reales no negativas.",
                        en="Multiplying by z* = a - bi cancels every imaginary term and guarantees real non-negative probabilities.",
                    ),
                ),
                QuizQuestion(
                    id="q2-pre0-conjugate-bra",
                    prompt=BiText(
                        es="Si u = (1, i) y v = (1, i), ¿cuánto vale el producto interno conjugado u*·v = ∑ u_k* v_k?",
                        en="If u = (1, i) and v = (1, i), what is the conjugated inner product u*·v = ∑ u_k* v_k?",
                    ),
                    options=[
                        BiText(
                            es="0 (el valor erróneo que aparece si se olvida conjugar el primer vector u)",
                            en="0 (the erroneous result obtained when forgetting to conjugate the first vector u)",
                        ),
                        BiText(
                            es="2i (suma imaginaria pura sin cancelar el factor i)",
                            en="2i (pure imaginary sum without canceling i)",
                        ),
                        BiText(
                            es="1 (promedio normalizado entre ambas coordenadas)",
                            en="1 (normalized average across both coordinates)",
                        ),
                        BiText(
                            es="2 (porque 1*·1 + i*·i = 1 + (-i)(i) = 1 + 1)",
                            en="2 (because 1*·1 + i*·i = 1 + (-i)(i) = 1 + 1)",
                        ),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Al conjugar u se obtiene (1, -i); luego 1·1 + (-i)(i) = 1 - i² = 2.",
                        en="Conjugating u gives (1, -i); then 1·1 + (-i)(i) = 1 - i² = 2.",
                    ),
                    misconception_tag="bra-conjugation",
                    tier2_prompt=BiText(
                        es="Nivel 2 · ¿Qué desastre matemático ocurriría si definiéramos el producto interno en ℂ² sin conjugar el primer vector?",
                        en="Tier 2 · What mathematical failure would occur if we defined the ℂ² inner product without conjugating the left vector?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Solo fallaría para vectores con entradas negativas reales, manteniendo intactos todos los complejos",
                            en="It would only fail for vectors with negative real entries while keeping complex ones intact",
                        ),
                        BiText(
                            es="Un vector no nulo como (1, i) tendría norma al cuadrado 1 + i² = 0, violando positividad",
                            en="A nonzero vector like (1, i) would get squared norm 1 + i² = 0, violating positivity",
                        ),
                        BiText(
                            es="Las matrices reales 2×2 dejarían de ser invertibles al multiplicarse con vectores columna complejos",
                            en="Real 2×2 matrices would stop being invertible when multiplied by complex column vectors",
                        ),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="Sin conjugación, (1, i)·(1, i) = 1 - 1 = 0, haciendo imposible medir longitudes en ℂ².",
                        en="Without conjugation, (1, i)·(1, i) = 1 - 1 = 0, breaking length measurement in ℂ².",
                    ),
                ),
                QuizQuestion(
                    id="q3-pre0-polar-form",
                    prompt=BiText(
                        es="¿Cuál es la forma polar r·e^{iθ} del número complejo z = -√3 + i?",
                        en="What is the polar form r·e^{iθ} of the complex number z = -√3 + i?",
                    ),
                    options=[
                        BiText(
                            es="2 · e^{i 5π/6}",
                            en="2 · e^{i 5π/6}",
                        ),
                        BiText(
                            es="2 · e^{-i π/6} (usando directamente arctan(-1/√3) sin corregir el cuadrante II)",
                            en="2 · e^{-i π/6} (using arctan(-1/√3) directly without correcting for quadrant II)",
                        ),
                        BiText(
                            es="4 · e^{i 5π/6} (olvidando extraer la raíz cuadrada en el cálculo de r)",
                            en="4 · e^{i 5π/6} (forgetting to take the square root when computing r)",
                        ),
                        BiText(
                            es="√2 · e^{i 3π/4}",
                            en="√2 · e^{i 3π/4}",
                        ),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="r = √((-√3)² + 1²) = 2, y como está en el segundo cuadrante (Re < 0, Im > 0), θ = atan2(1, -√3) = 5π/6.",
                        en="r = √((-√3)² + 1²) = 2, and in quadrant II (Re < 0, Im > 0) we have θ = atan2(1, -√3) = 5π/6.",
                    ),
                ),
                QuizQuestion(
                    id="q4-pre0-euler-phase",
                    prompt=BiText(
                        es="Según la fórmula de Euler, ¿a qué número cartesiano equivale exactamente e^{-iπ/2}?",
                        en="By Euler's formula, what Cartesian number does e^{-iπ/2} equal?",
                    ),
                    options=[
                        BiText(
                            es="-1 (media vuelta completa sobre el eje real negativo)",
                            en="-1 (a full half-turn onto the negative real axis)",
                        ),
                        BiText(
                            es="-i (porque cos(-π/2) + i sin(-π/2) = 0 - i)",
                            en="-i (because cos(-π/2) + i sin(-π/2) = 0 - i)",
                        ),
                        BiText(
                            es="1 - i (combinación unitaria diagonal en el cuarto cuadrante)",
                            en="1 - i (unit diagonal combination in the fourth quadrant)",
                        ),
                        BiText(
                            es="i (cuarto de vuelta en sentido horario sobre el eje imaginario)",
                            en="i (quarter-turn clockwise onto the positive imaginary axis)",
                        ),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="cos(-π/2) = 0 y sin(-π/2) = -1, por lo que e^{-iπ/2} = -i (un giro de 90° en sentido horario).",
                        en="cos(-π/2) = 0 and sin(-π/2) = -1, yielding e^{-iπ/2} = -i (a 90° clockwise rotation).",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si un estado cuántico tiene amplitudes (1/√2, e^{-iπ/2}/√2) y lo multiplicamos globalmente por i = e^{iπ/2}, ¿qué ocurre con las probabilidades de medir |0⟩ y |1⟩?",
                        en="Tier 2 · If a quantum state has amplitudes (1/√2, e^{-iπ/2}/√2) and we globally multiply by i = e^{iπ/2}, what happens to the measurement probabilities of |0⟩ and |1⟩?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Se intercambian por completo las probabilidades de |0⟩ y |1⟩ tras la rotación de fase",
                            en="The measurement probabilities of |0⟩ and |1⟩ swap completely after the phase rotation",
                        ),
                        BiText(
                            es="La probabilidad de |1⟩ crece a 1.0 porque i cancela a e^{-iπ/2} = -i",
                            en="The probability of |1⟩ grows to 1.0 because i cancels e^{-iπ/2} = -i",
                        ),
                        BiText(
                            es="Permanecen idénticas en 0.5 y 0.5 porque |e^{iπ/2} z| = |z| para cada componente",
                            en="They stay identical at 0.5 and 0.5 because |e^{iπ/2} z| = |z| for every component",
                        ),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="Un factor de fase global e^{iγ} tiene módulo 1 y conserva intactas todas las probabilidades |e^{iγ} z_k|² = |z_k|².",
                        en="A global phase factor e^{iγ} has unit modulus and leaves every probability |e^{iγ} z_k|² = |z_k|² invariant.",
                    ),
                ),
                QuizQuestion(
                    id="q5-pre0-roots-unity",
                    prompt=BiText(
                        es="Considera las 3 raíces cúbicas de la unidad ω⁰ = 1, ω¹ = e^{2πi/3}, ω² = e^{4πi/3}. ¿Cuánto vale su suma 1 + ω + ω²?",
                        en="Consider the 3 cube roots of unity ω⁰ = 1, ω¹ = e^{2πi/3}, ω² = e^{4πi/3}. What is their sum 1 + ω + ω²?",
                    ),
                    options=[
                        BiText(
                            es="3 (porque cada raíz unitaria tiene módulo igual a 1)",
                            en="3 (because each root of unity has unit modulus equal to 1)",
                        ),
                        BiText(
                            es="-1 (valor residual en el eje real negativo tras cancelar las partes imaginarias)",
                            en="-1 (residual value along the negative real axis after canceling imaginary parts)",
                        ),
                        BiText(
                            es="i√3 (componente vertical neta del triángulo equilátero unitario)",
                            en="i√3 (net vertical component of the unit equilateral triangle)",
                        ),
                        BiText(
                            es="0 (cancelación exacta por simetría sobre el círculo unitario)",
                            en="0 (exact symmetric cancellation around the unit circle)",
                        ),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Los tres vectores apuntan a 0°, 120° y 240° con igual longitud 1; sus componentes reales (1 - 1/2 - 1/2) e imaginarias (0 + √3/2 - √3/2) suman exactamente 0.",
                        en="The three unit vectors point at 0°, 120°, and 240°; real parts (1 - 1/2 - 1/2) and imaginary parts (0 + √3/2 - √3/2) sum to 0.",
                    ),
                ),
                QuizQuestion(
                    id="q6-pre0-interference-cross",
                    prompt=BiText(
                        es="Si z₁ = 1/2 y z₂ = (1/2) e^{iφ}, ¿para qué ángulo relativo φ ocurre interferencia destructiva total (|z₁ + z₂|² = 0)?",
                        en="If z₁ = 1/2 and z₂ = (1/2) e^{iφ}, for which relative phase φ does complete destructive interference occur (|z₁ + z₂|² = 0)?",
                    ),
                    options=[
                        BiText(
                            es="φ = π (e^{iπ} = -1 invierte el signo y cancela z₁)",
                            en="φ = π (e^{iπ} = -1 flips the sign and cancels z₁)",
                        ),
                        BiText(
                            es="φ = π/2 (la fase imaginaria i elimina automáticamente la componente real positiva)",
                            en="φ = π/2 (the imaginary phase i automatically eliminates the positive real component)",
                        ),
                        BiText(
                            es="φ = 2π (una vuelta completa devuelve el sistema a interferencia nula mínima)",
                            en="φ = 2π (a full turn brings the system back to minimum zero interference)",
                        ),
                        BiText(
                            es="φ = 0 (ambas amplitudes alineadas en el mismo sentido positivo)",
                            en="φ = 0 (both amplitudes aligned in the same positive direction)",
                        ),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="Con φ = π tenemos z₂ = (1/2)e^{iπ} = -1/2, luego z₁ + z₂ = 0 y |z₁ + z₂|² = 0.",
                        en="At φ = π we get z₂ = (1/2)e^{iπ} = -1/2, so z₁ + z₂ = 0 and |z₁ + z₂|² = 0.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-pre0-modulus-sq",
                    prompt=BiText(
                        es="Dada la amplitud compleja sin normalizar $z = {a} + ({b})i$, calcula su módulo al cuadrado $|z|^2 = z^* z$.",
                        en="Given the unnormalized complex amplitude $z = {a} + ({b})i$, compute its squared modulus $|z|^2 = z^* z$.",
                    ),
                    unit="",
                    numeric_answer=25.0,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$|z|^2 = ({a})^2 + ({b})^2$",
                        en="$|z|^2 = ({a})^2 + ({b})^2$",
                    ),
                    explanation=BiText(
                        es="Multiplicando por el conjugado $z^* = {a} - ({b})i$ se cancela la parte imaginaria y obtenemos $({a})^2 + ({b})^2$.",
                        en="Multiplying by $z^* = {a} - ({b})i$ cancels the imaginary term and yields $({a})^2 + ({b})^2$.",
                    ),
                    misconception_tag="complex-modulus-square",
                    variants=[
                        NumericVariant(params={"a": 3, "b": 4}, numeric_answer=25.0),
                        NumericVariant(params={"a": 5, "b": -12}, numeric_answer=169.0),
                        NumericVariant(params={"a": 6, "b": 8}, numeric_answer=100.0),
                    ],
                ),
                NumericQuestion(
                    id="num-pre0-euler-interference",
                    prompt=BiText(
                        es="Dos trayectorias convergen con amplitudes $z_1 = {c}$ y $z_2 = {c} e^{{i \\cdot {deg}^\\circ}}$. Calcula la probabilidad resultante $P = |z_1 + z_2|^2$.",
                        en="Two paths converge with amplitudes $z_1 = {c}$ and $z_2 = {c} e^{{i \\cdot {deg}^\\circ}}$. Compute the resulting probability $P = |z_1 + z_2|^2$.",
                    ),
                    unit="",
                    numeric_answer=0.75,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$P = 2 \\cdot ({c})^2 (1 + \\cos({deg}^\\circ))$",
                        en="$P = 2 \\cdot ({c})^2 (1 + \\cos({deg}^\\circ))$",
                    ),
                    explanation=BiText(
                        es="Expandiendo $|z_1 + z_2|^2 = |z_1|^2 + |z_2|^2 + 2\\operatorname{{Re}}(z_1^* z_2)$ obtenemos $2({c})^2(1 + \\cos({deg}^\\circ))$.",
                        en="Expanding $|z_1 + z_2|^2 = |z_1|^2 + |z_2|^2 + 2\\operatorname{{Re}}(z_1^* z_2)$ gives $2({c})^2(1 + \\cos({deg}^\\circ))$.",
                    ),
                    variants=[
                        NumericVariant(params={"c": 0.5, "deg": 60}, numeric_answer=0.75),
                        NumericVariant(params={"c": 0.5, "deg": 90}, numeric_answer=0.50),
                        NumericVariant(params={"c": 0.5, "deg": 120}, numeric_answer=0.25),
                    ],
                ),
                NumericQuestion(
                    id="num-pre0-born-normalized",
                    prompt=BiText(
                        es="Un qubit normalizado tiene amplitud $z = \\frac{{{a} + {b}i}}{{\\sqrt{{{d}}}}}$ en el estado $|1\\rangle$. ¿Cuál es exactamente la probabilidad $P(|1\\rangle) = |z|^2$?",
                        en="A normalized qubit has amplitude $z = \\frac{{{a} + {b}i}}{{\\sqrt{{{d}}}}}$ on state $|1\\rangle$. What is the exact probability $P(|1\\rangle) = |z|^2$?",
                    ),
                    unit="",
                    numeric_answer=0.50,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$P(|1\\rangle) = \\frac{{{a}^2 + {b}^2}}{{{d}}}$",
                        en="$P(|1\\rangle) = \\frac{{{a}^2 + {b}^2}}{{{d}}}$",
                    ),
                    explanation=BiText(
                        es="Por la regla de Born, $|z|^2 = ({a}^2 + {b}^2) / {d}$.",
                        en="By Born's rule, $|z|^2 = ({a}^2 + {b}^2) / {d}$.",
                    ),
                    misconception_tag="complex-modulus-square",
                    variants=[
                        NumericVariant(params={"a": 1, "b": 2, "d": 10}, numeric_answer=0.50),
                        NumericVariant(params={"a": 3, "b": 1, "d": 25}, numeric_answer=0.40),
                        NumericVariant(params={"a": 2, "b": 4, "d": 25}, numeric_answer=0.80),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Visual Complex Analysis",
                    authors_or_org="Tristan Needham (Oxford University Press)",
                    year=1997,
                    url="https://global.oup.com/academic/product/visual-complex-analysis-9780198534464",
                ),
                Reference(
                    title="Essence of Linear Algebra & Complex Numbers",
                    authors_or_org="3Blue1Brown (Grant Sanderson)",
                    year=2020,
                    url="https://www.3blue1brown.com/topics/linear-algebra",
                ),
            ],
            tags=["complex-numbers", "argand-plane", "euler-formula", "born-rule", "roots-of-unity"],
        ),
        Lesson(
            id="pre0-vectors-matrices",
            track_id="core-pre0",
            order=2,
            title=BiText(
                es="Vectores Columna, Regla de Oro de Matrices 2×2 y Cambio de Base",
                en="Column Vectors, the Golden Column Rule for 2×2 Matrices & Basis Change",
            ),
            summary=BiText(
                es="Vectores columna en ℝ² y ℂ², base estándar {|0⟩, |1⟩}, la regla de oro de las columnas de una matriz, catálogo visual de compuertas 2×2, composición no conmutativa, determinante, traza, inversa y cambio de base.",
                en="Column vectors in ℝ² and ℂ², standard basis {|0⟩, |1⟩}, the golden column rule for matrices, visual catalog of 2×2 gates, non-commuting composition, determinant, trace, inverse, and basis change.",
            ),
            difficulty="beginner",
            estimated_minutes=45,
            prerequisites=["pre0-complex-argand"],
            learning_objectives=[
                BiText(
                    es="Representar estados de un qubit como combinaciones lineales normalizadas α|0⟩ + β|1⟩ en ℝ² y ℂ² con longitud unitaria |α|² + |β|² = 1.",
                    en="Represent single-qubit states as normalized linear combinations α|0⟩ + β|1⟩ in ℝ² and ℂ² satisfying unit length |α|² + |β|² = 1.",
                ),
                BiText(
                    es="Leer y construir cualquier matriz 2×2 al instante mediante la Regla de Oro de las Columnas (columna 0 = M|0⟩, columna 1 = M|1⟩) para I, X, Z, H, Ry(θ) y proyectores singulares.",
                    en="Read and construct any 2×2 matrix immediately using the Golden Column Rule (column 0 = M|0⟩, column 1 = M|1⟩) across I, X, Z, H, Ry(θ), and singular projectors.",
                ),
                BiText(
                    es="Calcular composiciones AB ≠ BA de derecha a izquierda, determinantes, trazas, inversas y cambios de coordenadas entre las bases {|0⟩, |1⟩} y {|+⟩, |-⟩}.",
                    en="Compute right-to-left compositions AB ≠ BA, determinants, traces, inverses, and coordinate transformations between {|0⟩, |1⟩} and {|+⟩, |-⟩}.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Vectores Columna en ℝ² y ℂ², Base Estándar y Normalización",
                        en="1. Column Vectors in ℝ² & ℂ², Standard Basis & Normalization",
                    ),
                    body=BiText(
                        es=(
                            "Una vez que dominamos un número complejo individual, el siguiente paso es agrupar dos amplitudes en una lista vertical llamada **vector columna**. "
                            "Para un sistema de dos niveles (un bit clásico o un qubit cuántico), definimos los dos **vectores de la base estándar** (o base computacional):\n\n"
                            "$$|0\\rangle = \\begin{pmatrix} 1 \\\\ 0 \\end{pmatrix}, \\qquad |1\\rangle = \\begin{pmatrix} 0 \\\\ 1 \\end{pmatrix}$$\n\n"
                            "No te intimides por la simbología $|0\\rangle$: es simplemente un nombre elegante (llamado *ket* en notación de Dirac) para el primer vector coordenado $(1, 0)^T$ y $|1\\rangle$ para el segundo $(0, 1)^T$. "
                            "En el plano real $\\mathbb{R}^2$, $|0\\rangle$ apunta hacia el este y $|1\\rangle$ apunta hacia el norte; son perpendiculares entre sí y ambos miden exactamente $1$.\n\n"
                            "Cualquier estado general $|\\psi\\rangle$ se escribe como una **combinación lineal** de estos dos ladrillos fundamentales: $|\\psi\\rangle = \\alpha |0\\rangle + \\beta |1\\rangle = \\begin{pmatrix} \\alpha \\\\ \\beta \\end{pmatrix}$. "
                            "Si $\\alpha, \\beta \\in \\mathbb{R}$, el vector vive en $\\mathbb{R}^2$ y podemos dibujarlo directamente como una flecha en el plano cartesiano. Si $\\alpha, \\beta \\in \\mathbb{C}$, el vector vive en $\\mathbb{C}^2$. "
                            "Para que un vector represente un estado cuántico físicamente válido, sus probabilidades deben sumar $1$, lo cual exige que su **norma euclídea** valga $1$:\n\n"
                            "$$\\|\\psi\\| = \\sqrt{|\\alpha|^2 + |\\beta|^2} = 1 \\iff |\\alpha|^2 + |\\beta|^2 = 1$$\n\n"
                            "Si recibes un vector cualquiera distinto de cero, como $|v\\rangle = (3, 4i)^T$, **normalizarlo** consiste en dividir ambas entradas por su longitud $\\|v\\| = \\sqrt{3^2 + 4^2} = 5$, obteniendo el vector unitario $|\\psi\\rangle = (0.6, 0.8i)^T$ cuya suma de probabilidades es $0.36 + 0.64 = 1.00$.\n\n"
                            "Fíjate también en qué significa que dos vectores de la base estándar sean **ortonormales**: cada uno mide $1$ (normalizados) y son perpendiculares entre sí (ortogonales), porque su producto punto vale $1\\cdot 0 + 0\\cdot 1 = 0$. "
                            "Geométricamente, en $\\mathbb{R}^2$, todos los vectores unitarios reales forman un **círculo de radio $1$** alrededor del origen. "
                            "El estado $|0\\rangle$ está en $(1, 0)$ (este), $|1\\rangle$ en $(0, 1)$ (norte), $|+\\rangle = \\frac{1}{\\sqrt{2}}(1, 1)^T$ en la diagonal a $45^\\circ$ (noreste), y $|-\\rangle = \\frac{1}{\\sqrt{2}}(1, -1)^T$ en la diagonal a $-45^\\circ$ (sureste). "
                            "Nota que $-|0\\rangle = (-1, 0)^T$ apunta al oeste, exactamente en sentido opuesto a $|0\\rangle$, pero sigue dando $|{-1}|^2 = 1$ de probabilidad al medir $|0\\rangle$: cambiar el signo global invierte la flecha sin alterar los resultados de medición.\n\n"
                            "También puedes leer directamente las coordenadas $(\\alpha, \\beta)$ de cualquier estado usando la proyección geométrica: en la base estándar, $\\alpha$ es la sombra que proyecta el vector sobre el eje $|0\\rangle$ y $\\beta$ es la sombra sobre el eje $|1\\rangle$. "
                            "Cuando el vector pertenece a $\\mathbb{C}^2$ en lugar de $\\mathbb{R}^2$, cada una de esas dos sombras ya no es un simple número real sino una amplitud compleja completa, aunque la regla de longitud sigue siendo idéntica: sumas los módulos al cuadrado $|\\alpha|^2 + |\\beta|^2$ y verificas que el total valga exactamente $1$. "
                            "Si al sumar un vector de amplitudes obtienes una norma distinta de $1$, por ejemplo $\\sqrt{2}$ o $5$, ese vector aún no representa probabilidades válidas hasta que lo divides por su longitud total $\\|v\\|$."
                        ),
                        en=(
                            "Once you are comfortable with single complex numbers, the next step is packaging two amplitudes into a vertical list called a **column vector**. "
                            "For any two-level system (classical bit or quantum qubit), we define the two **standard basis vectors** (also called the computational basis):\n\n"
                            "$$|0\\rangle = \\begin{pmatrix} 1 \\\\ 0 \\end{pmatrix}, \\qquad |1\\rangle = \\begin{pmatrix} 0 \\\\ 1 \\end{pmatrix}$$\n\n"
                            "Do not let the bracket symbol $|0\\rangle$ intimidate you: it is simply a tidy label (called a *ket* in Dirac notation) for the first coordinate axis $(1, 0)^T$, while $|1\\rangle$ labels the second axis $(0, 1)^T$. "
                            "In the ordinary 2D real plane $\\mathbb{R}^2$, $|0\\rangle$ points east and $|1\\rangle$ points north; they are perpendicular and each has length $1$.\n\n"
                            "Every general state $|\\psi\\rangle$ is a **linear combination** of those two building blocks: $|\\psi\\rangle = \\alpha |0\\rangle + \\beta |1\\rangle = \\begin{pmatrix} \\alpha \\\\ \\beta \\end{pmatrix}$. "
                            "When $\\alpha, \\beta \\in \\mathbb{R}$, we can draw the vector directly as an arrow in $\\mathbb{R}^2$; when $\\alpha, \\beta \\in \\mathbb{C}$, the vector lives in $\\mathbb{C}^2$. "
                            "For a vector to represent a valid physical quantum state, its Born probabilities must sum to $1$, requiring unit **Euclidean norm**:\n\n"
                            "$$\\|\\psi\\| = \\sqrt{|\\alpha|^2 + |\\beta|^2} = 1 \\iff |\\alpha|^2 + |\\beta|^2 = 1$$\n\n"
                            "Whenever you start with an unnormalized nonzero vector such as $|v\\rangle = (3, 4i)^T$, **normalizing** simply divides every entry by its length $\\|v\\| = \\sqrt{3^2 + 4^2} = 5$, producing the unit state $|\\psi\\rangle = (0.6, 0.8i)^T$ whose probabilities sum cleanly to $0.36 + 0.64 = 1.00$.\n\n"
                            "Notice also what it means for the standard basis to be **orthonormal**: each vector has length $1$ (normalized) and they are perpendicular (orthogonal), since $1\\cdot 0 + 0\\cdot 1 = 0$. "
                            "Geometrically in $\\mathbb{R}^2$, every real normalized state sits on the **unit circle of radius $1$** centered at the origin. "
                            "Here $|0\\rangle$ sits at $(1, 0)$ (east), $|1\\rangle$ at $(0, 1)$ (north), $|+\\rangle = \\frac{1}{\\sqrt{2}}(1, 1)^T$ at $45^\\circ$ (northeast), and $|-\\rangle = \\frac{1}{\\sqrt{2}}(1, -1)^T$ at $-45^\\circ$ (southeast). "
                            "Notice that $-|0\\rangle = (-1, 0)^T$ points west, opposite to $|0\\rangle$, yet still gives $|{-1}|^2 = 1$ probability on $|0\\rangle$: flipping a global sign reverses the arrow without changing standalone measurement probabilities.\n\n"
                            "You can also interpret the coordinates $(\\alpha, \\beta)$ geometrically as shadows: $\\alpha$ is the projection along $|0\\rangle$ and $\\beta$ is the projection along $|1\\rangle$. "
                            "When moving from $\\mathbb{R}^2$ to $\\mathbb{C}^2$, each shadow carries a full complex amplitude rather than a real number, yet the length check remains unchanged: add the squared moduli $|\\alpha|^2 + |\\beta|^2$ and verify the total equals $1$. "
                            "Any nonzero vector whose length differs from $1$ must first be rescaled by $1/\\|v\\|$ before interpreting Born probabilities."
                        ),
                    ),
                    equations=[
                        r"|\psi\rangle = \alpha|0\rangle + \beta|1\rangle = \begin{pmatrix}\alpha \\ \beta\end{pmatrix}, \qquad \|\psi\|^2 = |\alpha|^2 + |\beta|^2 = 1",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-pre0-basis-coords",
                        prompt=BiText(
                            es="Tras normalizar el vector |v⟩ = (1, -2i)ᵀ, ¿cuál es su primera componente (la amplitud sobre |0⟩)?",
                            en="After normalizing the vector |v⟩ = (1, -2i)ᵀ, what is its first component (the amplitude on |0⟩)?",
                        ),
                        options=[
                            BiText(
                                es="1 / √5",
                                en="1 / √5",
                            ),
                            BiText(
                                es="1 / 5 (dividiendo directamente por la norma al cuadrado ||v||² en lugar de ||v||)",
                                en="1 / 5 (dividing directly by the squared norm ||v||² instead of the length ||v||)",
                            ),
                            BiText(
                                es="1 / √(-3) (calculando 1² + (-2i)² = 1 - 4 = -3 sin usar el conjugado)",
                                en="1 / √(-3) (computing 1² + (-2i)² = 1 - 4 = -3 without conjugation)",
                            ),
                        ],
                        correct_index=0,
                        explanation=BiText(
                            es="La norma es √(|1|² + |-2i|²) = √(1 + 4) = √5, por lo que |ψ⟩ = (1/√5, -2i/√5)ᵀ.",
                            en="The length is √(|1|² + |-2i|²) = √(1 + 4) = √5, so |ψ⟩ = (1/√5, -2i/√5)ᵀ.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. La Regla de Oro de las Columnas y el Catálogo Geométrico 2×2",
                        en="2. The Golden Column Rule & Geometric Catalog of 2×2 Matrices",
                    ),
                    body=BiText(
                        es=(
                            "Mucha gente memoriza el producto matriz-vector como una receta mecánica de filas por columnas, pero existe una visión geométrica diez veces más poderosa: **una matriz $2\\times 2$ es simplemente el registro de adónde envía los dos vectores base $|0\\rangle$ y $|1\\rangle$**. "
                            "Comprueba por multiplicación directa qué ocurre cuando aplicas $M = \\begin{pmatrix} m_{00} & m_{01} \\\\ m_{10} & m_{11} \\end{pmatrix}$ sobre $|0\\rangle$ y $|1\\rangle$:\n\n"
                            "$$M|0\\rangle = \\begin{pmatrix} m_{00} & m_{01} \\\\ m_{10} & m_{11} \\end{pmatrix}\\begin{pmatrix} 1 \\\\ 0 \\end{pmatrix} = \\begin{pmatrix} m_{00} \\\\ m_{10} \\end{pmatrix} = \\text{Columna } 0, \\qquad M|1\\rangle = \\begin{pmatrix} m_{01} \\\\ m_{11} \\end{pmatrix} = \\text{Columna } 1$$\n\n"
                            "Llamamos a esto la **Regla de Oro de las Columnas**: la columna izquierda de $M$ **es** $M|0\\rangle$ y la columna derecha **es** $M|1\\rangle$. "
                            "Por linealidad, para cualquier vector $|\\psi\\rangle = \\alpha|0\\rangle + \\beta|1\\rangle$, el resultado $M|\\psi\\rangle = \\alpha(M|0\\rangle) + \\beta(M|1\\rangle)$ mezcla las dos columnas con pesos $\\alpha$ y $\\beta$. "
                            "Veamos nuestro catálogo visual de las 6 matrices $2\\times 2$ fundamentales leídas con esta regla:\n"
                            "* **Identidad $I = \\begin{pmatrix} 1 & 0 \\\\ 0 & 1 \\end{pmatrix}$**: deja $|0\\rangle \\mapsto |0\\rangle$ y $|1\\rangle \\mapsto |1\\rangle$.\n"
                            "* **Inversor de bit (Pauli-$X$) $X = \\begin{pmatrix} 0 & 1 \\\\ 1 & 0 \\end{pmatrix}$**: envía $|0\\rangle \\mapsto |1\\rangle$ y $|1\\rangle \\mapsto |0\\rangle$ (reflexión respecto a la diagonal de $45^\\circ$).\n"
                            "* **Inversor de fase (Pauli-$Z$) $Z = \\begin{pmatrix} 1 & 0 \\\\ 0 & -1 \\end{pmatrix}$**: deja fijo $|0\\rangle \\mapsto |0\\rangle$ y refleja $|1\\rangle \\mapsto -|1\\rangle$.\n"
                            "* **Hadamard $H = \\frac{1}{\\sqrt{2}}\\begin{pmatrix} 1 & 1 \\\\ 1 & -1 \\end{pmatrix}$**: envía $|0\\rangle \\mapsto |+\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + |1\\rangle)$ y $|1\\rangle \\mapsto |-\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle - |1\\rangle)$.\n"
                            "* **Rotación $R_y(\\theta) = \\begin{pmatrix} \\cos(\\theta/2) & -\\sin(\\theta/2) \\\\ \\sin(\\theta/2) & \\cos(\\theta/2) \\end{pmatrix}$**: rota rígidamente ambos ejes un ángulo $\\theta/2$ en el plano real.\n"
                            "* **Proyector singular $P_0 = |0\\rangle\\langle 0| = \\begin{pmatrix} 1 & 0 \\\\ 0 & 0 \\end{pmatrix}$**: conserva $|0\\rangle$ pero aplasta $|1\\rangle \\mapsto 0$ (matriz de rango $1$ no invertible, asociada a una medición destructiva, nunca a una compuerta unitaria).\n\n"
                            "Observa cómo la Regla de Oro te permite **visualizar de inmediato** qué hace una matriz sobre todo el plano $\\mathbb{R}^2$. "
                            "Imagina el cuadrado unitario formado por las flechas $|0\\rangle$ y $|1\\rangle$: una matriz transforma ese cuadrado en un paralelogramo cuyos dos lados adyacentes son precisamente la Columna 0 y la Columna 1. "
                            "En una rotación $R_y(\\theta)$, ambos lados giran juntos conservando el ángulo de $90^\\circ$ y longitud $1$. "
                            "En $X$ y en $H$, el paralelogramo conserva área $1$ pero invierte su orientación como un espejo. "
                            "En el proyector $P_0$, el segundo lado desaparece en el origen, aplastando todo el cuadrado bidimensional sobre una simple línea horizontal de área cero."
                        ),
                        en=(
                            "Many learners memorize matrix-vector multiplication as a dry row-times-column chore, yet there is a geometric viewpoint ten times clearer: **a $2\\times 2$ matrix is simply a lookup table storing where the two basis vectors $|0\\rangle$ and $|1\\rangle$ land**. "
                            "Check directly what happens when $M = \\begin{pmatrix} m_{00} & m_{01} \\\\ m_{10} & m_{11} \\end{pmatrix}$ acts on $|0\\rangle$ and $|1\\rangle$:\n\n"
                            "$$M|0\\rangle = \\begin{pmatrix} m_{00} & m_{01} \\\\ m_{10} & m_{11} \\end{pmatrix}\\begin{pmatrix} 1 \\\\ 0 \\end{pmatrix} = \\begin{pmatrix} m_{00} \\\\ m_{10} \\end{pmatrix} = \\text{Column } 0, \\qquad M|1\\rangle = \\begin{pmatrix} m_{01} \\\\ m_{11} \\end{pmatrix} = \\text{Column } 1$$\n\n"
                            "We call this the **Golden Column Rule**: column $0$ of $M$ **is** $M|0\\rangle$, and column $1$ **is** $M|1\\rangle$. "
                            "By linearity, applying $M$ to any $|\\psi\\rangle = \\alpha|0\\rangle + \\beta|1\\rangle$ gives $M|\\psi\\rangle = \\alpha(M|0\\rangle) + \\beta(M|1\\rangle)$: a weighted blend of the two columns. "
                            "Reading our visual catalog of six fundamental $2\\times 2$ matrices becomes effortless:\n"
                            "* **Identity $I = \\begin{pmatrix} 1 & 0 \\\\ 0 & 1 \\end{pmatrix}$**: fixes $|0\\rangle \\mapsto |0\\rangle$ and $|1\\rangle \\mapsto |1\\rangle$.\n"
                            "* **Bit-flip (Pauli-$X$) $X = \\begin{pmatrix} 0 & 1 \\\\ 1 & 0 \\end{pmatrix}$**: swaps $|0\\rangle \\mapsto |1\\rangle$ and $|1\\rangle \\mapsto |0\\rangle$ (reflection across the $45^\\circ$ line).\n"
                            "* **Phase-flip (Pauli-$Z$) $Z = \\begin{pmatrix} 1 & 0 \\\\ 0 & -1 \\end{pmatrix}$**: leaves $|0\\rangle \\mapsto |0\\rangle$ fixed and flips $|1\\rangle \\mapsto -|1\\rangle$.\n"
                            "* **Hadamard $H = \\frac{1}{\\sqrt{2}}\\begin{pmatrix} 1 & 1 \\\\ 1 & -1 \\end{pmatrix}$**: maps $|0\\rangle \\mapsto |+\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle + |1\\rangle)$ and $|1\\rangle \\mapsto |-\\rangle = \\frac{1}{\\sqrt{2}}(|0\\rangle - |1\\rangle)$.\n"
                            "* **Rotation $R_y(\\theta) = \\begin{pmatrix} \\cos(\\theta/2) & -\\sin(\\theta/2) \\\\ \\sin(\\theta/2) & \\cos(\\theta/2) \\end{pmatrix}$**: rigidly rotates both basis vectors by $\\theta/2$ in the real plane.\n"
                            "* **Singular projector $P_0 = |0\\rangle\\langle 0| = \\begin{pmatrix} 1 & 0 \\\\ 0 & 0 \\end{pmatrix}$**: keeps $|0\\rangle$ but crushes $|1\\rangle \\mapsto 0$ (rank-1 non-invertible collapse, modeling measurement rather than a unitary gate).\n\n"
                            "Notice how the Golden Column Rule lets you **visualize instantly** what any $2\\times 2$ matrix does to the entire $\\mathbb{R}^2$ plane. "
                            "Picture the unit square spanned by $|0\\rangle$ and $|1\\rangle$: a matrix morphs that square into a parallelogram whose two edges are literally Column 0 and Column 1. "
                            "For rotation $R_y(\\theta)$, both edges swing rigidly together while preserving their $90^\\circ$ angle and unit length. "
                            "For $X$ and $H$, the parallelogram keeps unit area $1$ but flips handedness like a mirror reflection. "
                            "For projector $P_0$, the second edge shrinks to the origin, squashing the entire 2D square flat onto a 1D horizontal line of zero area."
                        ),
                    ),
                    equations=[
                        r"M = \begin{pmatrix} | & | \\ M|0\rangle & M|1\rangle \\ | & | \end{pmatrix}, \qquad M(\alpha|0\rangle + \beta|1\rangle) = \alpha(M|0\rangle) + \beta(M|1\rangle)",
                        r"X = \begin{pmatrix}0&1\\1&0\end{pmatrix}, \quad Z = \begin{pmatrix}1&0\\0&-1\end{pmatrix}, \quad H = \frac{1}{\sqrt{2}}\begin{pmatrix}1&1\\1&-1\end{pmatrix}",
                    ],
                    code_example=(
                        "import math\n"
                        "import numpy as np\n\n"
                        "ket0 = np.array([1.0, 0.0], dtype=complex)\n"
                        "ket1 = np.array([0.0, 1.0], dtype=complex)\n"
                        "H = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex) / math.sqrt(2.0)\n"
                        "theta = math.pi / 3.0\n"
                        "Ry = np.array([\n"
                        "    [math.cos(theta / 2.0), -math.sin(theta / 2.0)],\n"
                        "    [math.sin(theta / 2.0), math.cos(theta / 2.0)],\n"
                        "], dtype=complex)\n"
                        "P0 = np.outer(ket0, ket0.conj())\n\n"
                        "print('Golden Column Rule H|0> == H[:,0]?:', np.allclose(H @ ket0, H[:, 0]))\n"
                        "print('Golden Column Rule Ry|1> == Ry[:,1]?:', np.allclose(Ry @ ket1, Ry[:, 1]))\n"
                        "print('Singular P0|1>:', P0 @ ket1, 'det(P0)=', np.linalg.det(P0))\n"
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-pre0-golden-columns",
                        prompt=BiText(
                            es="Quieres construir una matriz 2×2 M que envíe |0⟩ → -|1⟩ y |1⟩ → |0⟩. Usando la Regla de Oro de las Columnas, ¿cuál es M?",
                            en="You want a 2×2 matrix M that maps |0⟩ → -|1⟩ and |1⟩ → |0⟩. Using the Golden Column Rule, what is M?",
                        ),
                        options=[
                            BiText(
                                es="[[0, -1], [1, 0]] (colocando M|0⟩ en la primera fila en lugar de la primera columna)",
                                en="[[0, -1], [1, 0]] (placing M|0⟩ along the first row instead of the first column)",
                            ),
                            BiText(
                                es="[[-1, 0], [0, 1]] (diagonalizando directamente las fases de los dos estados de entrada)",
                                en="[[-1, 0], [0, 1]] (directly putting input-state phase signs along the main diagonal)",
                            ),
                            BiText(
                                es="[[0, 1], [-1, 0]] (columna 0 = (0, -1)ᵀ y columna 1 = (1, 0)ᵀ)",
                                en="[[0, 1], [-1, 0]] (column 0 = (0, -1)ᵀ and column 1 = (1, 0)ᵀ)",
                            ),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="La columna 0 es M|0⟩ = -|1⟩ = (0, -1)ᵀ y la columna 1 es M|1⟩ = |0⟩ = (1, 0)ᵀ.",
                            en="Column 0 is M|0⟩ = -|1⟩ = (0, -1)ᵀ and column 1 is M|1⟩ = |0⟩ = (1, 0)ᵀ.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Composición de Matrices (AB ≠ BA), Determinante, Traza e Inversa",
                        en="3. Matrix Composition (AB ≠ BA), Determinant, Trace & Inverse",
                    ),
                    body=BiText(
                        es=(
                            "Cuando aplicamos primero una transformación $B$ sobre $|\\psi\\rangle$ y después aplicamos $A$ al resultado, escribimos $(AB)|\\psi\\rangle = A(B|\\psi\\rangle)$. "
                            "Presta mucha atención al **orden de derecha a izquierda**: en la expresión $AB|\\psi\\rangle$, la matriz más cercana al vector ($B$) actúa **primero**, y $A$ actúa **después** (al revés que al leer un diagrama de circuito de izquierda a derecha!). "
                            "Además, el orden importa drásticamente porque las matrices en general **no conmutan** ($AB \\neq BA$): si aplicas $Z$ después de $X$ sobre $|0\\rangle$ obtienes $ZX|0\\rangle = Z|1\\rangle = -|1\\rangle$, pero si aplicas $X$ después de $Z$ obtienes $XZ|0\\rangle = X|0\\rangle = +|1\\rangle$.\n\n"
                            "Para diagnosticar cualquier matriz $2\\times 2$ $M = \\begin{pmatrix} a & b \\\\ c & d \\end{pmatrix}$ disponemos de tres invariantes y herramientas rápidas:\n"
                            "* **Determinante** $\\det(M) = ad - bc$: mide el factor de escala del área (con signo si hay reflexión). Si $\\det(M) = 0$, como en el proyector $P_0$, la transformación aplasta el plano y pierde información irreversiblemente. Además cumple $\\det(AB) = \\det(A)\\det(B)$.\n"
                            "* **Traza** $\\operatorname{Tr}(M) = a + d$: suma de la diagonal principal. Sorprendentemente, la traza es invariante bajo cambios de base y satisface la propiedad cíclica $\\operatorname{Tr}(AB) = \\operatorname{Tr}(BA)$, aunque $AB \\neq BA$.\n"
                            "* **Inversa** $M^{-1}$: solo existe cuando $\\det(M) \\neq 0$ y viene dada por $M^{-1} = \\frac{1}{ad - bc}\\begin{pmatrix} d & -b \\\\ -c & a \\end{pmatrix}$. En el caso especial de las compuertas cuánticas unitarias, deshacer la operación no requiere calcular determinantes: simplemente aplicas la transpuesta conjugada $U^{-1} = U^\\dagger$.\n\n"
                            "Comprobemos con un ejemplo numérico rápido la composición de derecha a izquierda: sean $A = \\begin{pmatrix} 1 & 1 \\\\ 0 & 1 \\end{pmatrix}$ y $B = \\begin{pmatrix} 2 & 0 \\\\ 0 & -1 \\end{pmatrix}$. "
                            "Calculamos $AB$ aplicando $A$ a cada columna de $B$: $A\\binom{2}{0} = \\binom{2}{0}$ y $A\\binom{0}{-1} = \\binom{-1}{-1}$, por lo que $AB = \\begin{pmatrix} 2 & -1 \\\\ 0 & -1 \\end{pmatrix}$. "
                            "Si invertimos el orden a $BA$, aplicamos $B$ a las columnas de $A$ y obtenemos $\\begin{pmatrix} 2 & 2 \\\\ 0 & -1 \\end{pmatrix} \\neq AB$. "
                            "Sin embargo, verifica los invariantes: $\\det(AB) = -2 = \\det(BA)$ y $\\operatorname{Tr}(AB) = 2 + (-1) = 1 = \\operatorname{Tr}(BA)$."
                        ),
                        en=(
                            "When we apply transformation $B$ to $|\\psi\\rangle$ first and then apply $A$ to the output, we write $(AB)|\\psi\\rangle = A(B|\\psi\\rangle)$. "
                            "Watch the **right-to-left evaluation order**: in $AB|\\psi\\rangle$, the matrix closest to the ket ($B$) acts **first**, and $A$ acts **second** (the reverse of reading a circuit diagram from left to right!). "
                            "Furthermore, order genuinely changes the outcome because matrices generally **do not commute** ($AB \\neq BA$): applying $Z$ after $X$ to $|0\\rangle$ yields $ZX|0\\rangle = Z|1\\rangle = -|1\\rangle$, whereas $X$ after $Z$ yields $XZ|0\\rangle = X|0\\rangle = +|1\\rangle$.\n\n"
                            "To diagnose any $2\\times 2$ matrix $M = \\begin{pmatrix} a & b \\\\ c & d \\end{pmatrix}$ we rely on three crisp algebraic tools:\n"
                            "* **Determinant** $\\det(M) = ad - bc$: measures signed area scaling (negative when orientation flips). Whenever $\\det(M) = 0$, as for projector $P_0$, the map collapses space and permanently destroys information. It obeys $\\det(AB) = \\det(A)\\det(B)$.\n"
                            "* **Trace** $\\operatorname{Tr}(M) = a + d$: sum of the main diagonal entries. Remarkably, trace is basis-independent and satisfies the cyclic rule $\\operatorname{Tr}(AB) = \\operatorname{Tr}(BA)$ even when $AB \\neq BA$.\n"
                            "* **Inverse** $M^{-1}$: exists if and only if $\\det(M) \\neq 0$, given by $M^{-1} = \\frac{1}{ad - bc}\\begin{pmatrix} d & -b \\\\ -c & a \\end{pmatrix}$. For unitary quantum gates, inverting is even faster: simply take the conjugate transpose $U^{-1} = U^\\dagger$.\n\n"
                            "Let us verify right-to-left composition with a quick numerical example: let $A = \\begin{pmatrix} 1 & 1 \\\\ 0 & 1 \\end{pmatrix}$ and $B = \\begin{pmatrix} 2 & 0 \\\\ 0 & -1 \\end{pmatrix}$. "
                            "To find $AB$, apply $A$ to each column of $B$: $A\\binom{2}{0} = \\binom{2}{0}$ and $A\\binom{0}{-1} = \\binom{-1}{-1}$, yielding $AB = \\begin{pmatrix} 2 & -1 \\\\ 0 & -1 \\end{pmatrix}$. "
                            "Reversing the order to $BA$ applies $B$ to the columns of $A$, giving $\\begin{pmatrix} 2 & 2 \\\\ 0 & -1 \\end{pmatrix} \\neq AB$. "
                            "Yet check both invariants: $\\det(AB) = -2 = \\det(BA)$ and $\\operatorname{Tr}(AB) = 2 + (-1) = 1 = \\operatorname{Tr}(BA)$."
                        ),
                    ),
                    equations=[
                        r"(AB)|\psi\rangle = A(B|\psi\rangle), \qquad XZ = -ZX \neq ZX",
                        r"\det(M) = ad - bc, \qquad \operatorname{Tr}(M) = a + d, \qquad M^{-1} = \frac{1}{\det(M)}\begin{pmatrix}d & -b \\ -c & a\end{pmatrix}",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Teorema de Imagen de Columnas · Prueba Visual de H² = I y HZH = X",
                            en="Column-Image Theorem · Visual Proof of H² = I and HZH = X",
                        ),
                        summary=BiText(
                            es="Demostración limpia usando exclusivamente las imágenes de |0⟩ y |1⟩, sin multiplicar entradas matriciales una por una.",
                            en="Clean proof tracking only the basis images of |0⟩ and |1⟩ without tedious entry-by-entry matrix multiplication.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Acción de H sobre los vectores base", en="Step 1 · Action of H on basis vectors"),
                                explanation=BiText(
                                    es="Por la Regla de Oro leemos directamente las dos columnas de H: |0⟩ va a |+⟩ y |1⟩ va a |-⟩.",
                                    en="By the Golden Column Rule we read off both columns of H: |0⟩ goes to |+⟩ and |1⟩ goes to |-⟩.",
                                ),
                                equation=r"H|0\rangle = |+\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}}, \qquad H|1\rangle = |-\rangle = \frac{|0\rangle - |1\rangle}{\sqrt{2}}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Prueba de H² = I por linealidad", en="Step 2 · Proof of H² = I by linearity"),
                                explanation=BiText(
                                    es="Aplicamos H por segunda vez sobre H|0⟩ y H|1⟩: las amplitudes de |1⟩ en H|0⟩ se cancelan y las de |0⟩ suman 1.",
                                    en="Apply H a second time to H|0⟩ and H|1⟩: the |1⟩ terms in H|0⟩ cancel while the |0⟩ terms reinforce to 1.",
                                ),
                                equation=r"H^2|0\rangle = \frac{H|0\rangle + H|1\rangle}{\sqrt{2}} = \frac{|+\rangle + |-\rangle}{\sqrt{2}} = |0\rangle, \qquad H^2|1\rangle = \frac{|+\rangle - |-\rangle}{\sqrt{2}} = |1\rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Acción de Z en medio de HZH", en="Step 3 · Action of Z inside HZH"),
                                explanation=BiText(
                                    es="Como Z deja intacto |0⟩ y cambia el signo de |1⟩, Z intercambia |+⟩ ↔ |-⟩.",
                                    en="Since Z fixes |0⟩ and flips the sign of |1⟩, Z swaps |+⟩ ↔ |-⟩.",
                                ),
                                equation=r"Z|+\rangle = \frac{Z|0\rangle + Z|1\rangle}{\sqrt{2}} = |-\rangle, \qquad Z|-\rangle = |+\rangle",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 4 · Identificación de columnas de HZH con X", en="Step 4 · Matching columns of HZH with X"),
                                explanation=BiText(
                                    es="Aplicando el segundo H recuperamos HZH|0⟩ = H|-⟩ = |1⟩ y HZH|1⟩ = H|+⟩ = |0⟩. Al coincidir en ambas columnas base, HZH = X.",
                                    en="Applying the final H yields HZH|0⟩ = H|-⟩ = |1⟩ and HZH|1⟩ = H|+⟩ = |0⟩. Matching on both basis columns proves HZH = X.",
                                ),
                                equation=r"(HZH)|0\rangle = |1\rangle = X|0\rangle, \quad (HZH)|1\rangle = |0\rangle = X|1\rangle \implies HZH = X",
                            ),
                        ],
                        takeaway=BiText(
                            es="Dos matrices 2×2 son idénticas si y solo si envían |0⟩ y |1⟩ al mismo par de vectores resultado; rastrear bases supera siempre al cálculo bruto.",
                            en="Two 2×2 matrices are equal if and only if they map |0⟩ and |1⟩ to the exact same output vectors; basis tracking always beats brute-force arithmetic.",
                        ),
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Cambio de Base: {|0⟩, |1⟩} ↔ {|+⟩, |−⟩} y Operadores en Nuevas Coordenadas",
                        en="4. Basis Change: {|0⟩, |1⟩} ↔ {|+⟩, |−⟩} & Operators in New Coordinates",
                    ),
                    body=BiText(
                        es=(
                            "La base estándar $\\{|0\\rangle, |1\\rangle\\}$ es cómoda para leer bits clásicos, pero no tiene ningún privilegio físico especial. "
                            "En computación cuántica trabajamos constantemente con la **base de Hadamard (base $X$)** formada por los dos estados perpendiculares:\n\n"
                            "$$|+\\rangle = \\frac{|0\\rangle + |1\\rangle}{\\sqrt{2}}, \\qquad |-\\rangle = \\frac{|0\\rangle - |1\\rangle}{\\sqrt{2}}$$\n\n"
                            "¿Cómo cambiamos las coordenadas de un mismo vector $|\\psi\\rangle = \\alpha|0\\rangle + \\beta|1\\rangle$ para reescribirlo como $|\\psi\\rangle = c_+ |+\\rangle + c_- |-\\rangle$? "
                            "Sumando y restando las definiciones de $|+\\rangle$ y $|-\\rangle$ despejamos inmediatamente $|0\\rangle = (|+\\rangle + |-\\rangle)/\\sqrt{2}$ y $|1\\rangle = (|+\\rangle - |-\\rangle)/\\sqrt{2}$. "
                            "Sustituyendo en $|\\psi\\rangle$ resulta $c_+ = (\\alpha + \\beta)/\\sqrt{2}$ y $c_- = (\\alpha - \\beta)/\\sqrt{2}$. "
                            "Observa que ese par de coeficientes $(c_+, c_-)^T$ es exactamente $H\\begin{pmatrix}\\alpha\\\\\\beta\\end{pmatrix}$ porque $H = H^\\dagger = H^{-1}$ es su propia inversa.\n\n"
                            "Lo mismo ocurre con las matrices: si en las coordenadas $Z$ una transformación se escribe $M_Z$, su expresión en las coordenadas $X$ viene dada por la transformación de semejanza $M_X = H M_Z H$. "
                            "Esto revela el significado geométrico profundo de la identidad $H Z H = X$ que acabamos de demostrar: **un inversor de fase $Z$ en la base $\\{|0\\rangle, |1\\rangle\\}$ es exactamente un inversor de bit $X$ en la base $\\{|+\\rangle, |-\\rangle\\}$** (intercambia $|+\\rangle \\leftrightarrow |-\\rangle$).\n\n"
                            "¿Por qué esta habilidad de cambiar de base es tan valiosa en ingeniería cuántica? "
                            "Primero, porque el hardware físico casi siempre mide únicamente en la base estándar $\\{|0\\rangle, |1\\rangle\\}$. "
                            "Si un algoritmo necesita medir en la base diagonal $\\{|+\\rangle, |-\\rangle\\}$, basta insertar una compuerta $H$ justo antes del detector en $Z$: medir $Z$ tras aplicar $H$ equivale matemáticamente a medir en la base $X$, ya que $\\langle 0 | H |\\psi\\rangle = \\langle + |\\psi\\rangle$ y $\\langle 1 | H |\\psi\\rangle = \\langle - |\\psi\\rangle$. "
                            "Segundo, porque diagonalizar un operador mediante cambio de base convierte potencias difíciles como $X^{101}$ en el cálculo trivial $H Z^{101} H = H Z H = X$."
                        ),
                        en=(
                            "The standard basis $\\{|0\\rangle, |1\\rangle\\}$ is convenient for reading classical bits, yet it holds no privileged status in physics. "
                            "Quantum computing constantly switches to the **Hadamard basis ($X$-basis)** built from the two perpendicular unit states:\n\n"
                            "$$|+\\rangle = \\frac{|0\\rangle + |1\\rangle}{\\sqrt{2}}, \\qquad |-\\rangle = \\frac{|0\\rangle - |1\\rangle}{\\sqrt{2}}$$\n\n"
                            "How do we translate a fixed vector $|\\psi\\rangle = \\alpha|0\\rangle + \\beta|1\\rangle$ into its new coordinates $|\\psi\\rangle = c_+ |+\\rangle + c_- |-\\rangle$? "
                            "Adding and subtracting the definitions of $|+\\rangle$ and $|-\\rangle$ immediately gives $|0\\rangle = (|+\\rangle + |-\\rangle)/\\sqrt{2}$ and $|1\\rangle = (|+\\rangle - |-\\rangle)/\\sqrt{2}$. "
                            "Substituting into $|\\psi\\rangle$ yields $c_+ = (\\alpha + \\beta)/\\sqrt{2}$ and $c_- = (\\alpha - \\beta)/\\sqrt{2}$. "
                            "Notice that this new coordinate vector $(c_+, c_-)^T$ is identically $H\\begin{pmatrix}\\alpha\\\\\\beta\\end{pmatrix}$, because $H = H^\\dagger = H^{-1}$ is its own inverse.\n\n"
                            "The same translation governs operators: if an operator has matrix $M_Z$ in $Z$-coordinates, its matrix in $X$-coordinates is the similarity transform $M_X = H M_Z H$. "
                            "This unlocks the geometric meaning behind $H Z H = X$ that we just proved: **a phase-flip $Z$ in the $\\{|0\\rangle, |1\\rangle\\}$ basis is literally a bit-flip $X$ in the $\\{|+\\rangle, |-\\rangle\\}$ basis** (swapping $|+\\rangle \\leftrightarrow |-\\rangle$).\n\n"
                            "Why is basis changing one of the most useful habits in quantum engineering? "
                            "First, physical detectors almost always measure solely in the computational basis $\\{|0\\rangle, |1\\rangle\\}$. "
                            "Whenever an algorithm asks you to measure in the diagonal basis $\\{|+\\rangle, |-\\rangle\\}$, you simply place a Hadamard gate $H$ right before the $Z$-measurement: measuring $Z$ after $H$ is mathematically identical to measuring in the $X$-basis, since $\\langle 0 | H |\\psi\\rangle = \\langle + |\\psi\\rangle$ and $\\langle 1 | H |\\psi\\rangle = \\langle - |\\psi\\rangle$. "
                            "Second, diagonalizing an operator by changing basis turns high matrix powers like $X^{101}$ into the instant calculation $H Z^{101} H = H Z H = X$."
                        ),
                    ),
                    equations=[
                        r"\begin{pmatrix} c_+ \\ c_- \end{pmatrix} = H \begin{pmatrix} \alpha \\ \beta \end{pmatrix}, \qquad M_X = H M_Z H",
                    ],
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Cambio de Base y Probabilidades de |ψ⟩ = (3|0⟩ + 4|1⟩)/5",
                            en="Worked Example · Basis Change & Probabilities of |ψ⟩ = (3|0⟩ + 4|1⟩)/5",
                        ),
                        problem=BiText(
                            es="Dado $|\\psi\\rangle = \\frac{3}{5}|0\\rangle + \\frac{4}{5}|1\\rangle$, expresa $|\\psi\\rangle$ en la base $\\{|+\\rangle, |-\\rangle\\}$, calcula $P(+)$ y $P(-)$ confirmando que suman $1$, y comprueba la identidad $H X H = Z$.",
                            en="Given $|\\psi\\rangle = \\frac{3}{5}|0\\rangle + \\frac{4}{5}|1\\rangle$, express $|\\psi\\rangle$ in the $\\{|+\\rangle, |-\\rangle\\}$ basis, compute $P(+)$ and $P(-)$ verifying they sum to $1$, and check $H X H = Z$.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Cambio de coordenadas con H", en="Step 1 · Coordinate change via H"),
                                explanation=BiText(
                                    es="Multiplicamos H por el vector columna (3/5, 4/5)ᵀ para obtener c₊ y c₋.",
                                    en="Multiply H by column vector (3/5, 4/5)ᵀ to find c₊ and c₋.",
                                ),
                                equation=r"\begin{pmatrix} c_+ \\ c_- \end{pmatrix} = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}\begin{pmatrix} 3/5 \\ 4/5 \end{pmatrix} = \frac{1}{5\sqrt{2}}\begin{pmatrix} 7 \\ -1 \end{pmatrix}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Probabilidades en la nueva base", en="Step 2 · Probabilities in the new basis"),
                                explanation=BiText(
                                    es="Elevamos al cuadrado cada amplitud en la base {|+⟩, |-⟩} y verificamos conservación total de la norma.",
                                    en="Square each amplitude in the {|+⟩, |-⟩} basis and confirm total norm conservation.",
                                ),
                                equation=r"P(+) = \frac{49}{50} = 0.98, \qquad P(-) = \frac{1}{50} = 0.02, \qquad P(+) + P(-) = 1.00",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Diagonalización de X mediante H", en="Step 3 · Diagonalizing X via H"),
                                explanation=BiText(
                                    es="Como |+⟩ y |-⟩ son autovectores de X con autovalores +1 y -1, cambiar a la base X convierte X en la matriz diagonal Z.",
                                    en="Because |+⟩ and |-⟩ are eigenstates of X with eigenvalues +1 and -1, changing to the X-basis diagonalizes X into Z.",
                                ),
                                equation=r"H X H = Z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}",
                            ),
                        ],
                        result=BiText(
                            es="En la base de Hadamard, $|\\psi\\rangle = \\frac{7}{5\\sqrt{2}}|+\\rangle - \\frac{1}{5\\sqrt{2}}|-\\rangle$, dando $P(+) = 0.98$ y $P(-) = 0.02$.",
                            en="In the Hadamard basis, $|\\psi\\rangle = \\frac{7}{5\\sqrt{2}}|+\\rangle - \\frac{1}{5\\sqrt{2}}|-\\rangle$, giving $P(+) = 0.98$ and $P(-) = 0.02$.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n\n"
                            "psi_z = np.array([3.0, 4.0], dtype=complex) / 5.0\n"
                            "H = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex) / math.sqrt(2.0)\n"
                            "X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)\n"
                            "Z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)\n\n"
                            "psi_x = H @ psi_z\n"
                            "p_plus = float(abs(psi_x[0]) ** 2)\n"
                            "p_minus = float(abs(psi_x[1]) ** 2)\n"
                            "assert np.isclose(p_plus, 0.98) and np.isclose(p_minus, 0.02)\n"
                            "assert np.allclose(H @ X @ H, Z)\n"
                            "print(f'Basis X probabilities: P(+)={p_plus:.2f}, P(-)={p_minus:.2f}; HXH == Z verified')\n"
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-pre0-basis-change",
                        prompt=BiText(
                            es="Si un vector tiene coordenadas (1, 0)ᵀ en la base estándar (es decir, es |0⟩), ¿cuáles son sus coordenadas en la base de Hadamard {|+⟩, |-⟩}?",
                            en="If a vector has standard-basis coordinates (1, 0)ᵀ (meaning it is |0⟩), what are its coordinates in the Hadamard basis {|+⟩, |-⟩}?",
                        ),
                        options=[
                            BiText(
                                es="(1, 0)ᵀ porque todo vector unitario conserva invariantes sus componentes al cambiar entre bases ortonormales",
                                en="(1, 0)ᵀ because every unit vector keeps invariant components when switching between orthonormal bases",
                            ),
                            BiText(
                                es="(1/√2, 1/√2)ᵀ porque |0⟩ = (|+⟩ + |-⟩)/√2",
                                en="(1/√2, 1/√2)ᵀ because |0⟩ = (|+⟩ + |-⟩)/√2",
                            ),
                            BiText(
                                es="(1/√2, -1/√2)ᵀ porque el signo negativo aparece siempre en el segundo componente al proyectar sobre |-⟩",
                                en="(1/√2, -1/√2)ᵀ because a minus sign always appears on the second entry when projecting onto |-⟩",
                            ),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="Aplicando H a |0⟩ obtenemos H|0⟩ = (1/√2, 1/√2)ᵀ, luego |0⟩ = (|+⟩ + |-⟩)/√2.",
                            en="Applying H to |0⟩ gives H|0⟩ = (1/√2, 1/√2)ᵀ, so |0⟩ = (|+⟩ + |-⟩)/√2.",
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="linear_algebra",
                preset_id="hadamard_plus_one",
                title=BiText(
                    es="Laboratorio de Columnas de Hadamard, Unitariedad y Hermiticidad",
                    en="Hadamard Columns, Unitarity & Hermiticity Lab",
                ),
                instructions=BiText(
                    es="Inspecciona las columnas de la matriz de Hadamard en el laboratorio, observa adónde mapea |0⟩ y |1⟩, y comprueba que H cumple simultáneamente ser unitaria (conserva longitudes) y hermítica (H† = H, por lo tanto H² = I).",
                    en="Inspect the columns of the Hadamard matrix in the lab, see where |0⟩ and |1⟩ map, and confirm that H is simultaneously unitary (norm-preserving) and Hermitian (H† = H, hence H² = I).",
                ),
                missions=[
                    LabMission(
                        id="mis-pre0-hadamard-cols",
                        title=BiText(
                            es="Misión · Verifica que H es Unitaria y Hermítica",
                            en="Mission · Verify H is Both Unitary and Hermitian",
                        ),
                        poe_predict_prompt=BiText(
                            es="Al analizar la matriz de Hadamard H = (1/√2)[[1, 1], [1, -1]], ¿por qué es su propia inversa (H² = I)?",
                            en="When analyzing the Hadamard matrix H = (1/√2)[[1, 1], [1, -1]], why is it its own inverse (H² = I)?",
                        ),
                        poe_predict_options=[
                            BiText(
                                es="Porque H es real, simétrica (H† = H) y además unitaria (H†H = I), luego H·H = I",
                                en="Because H is real symmetric (H† = H) as well as unitary (H†H = I), so H·H = I",
                            ),
                            BiText(
                                es="Porque todas las matrices 2×2 invertibles con determinante no nulo cumplen M² = I",
                                en="Because every invertible 2×2 matrix with nonzero determinant automatically satisfies M² = I",
                            ),
                            BiText(
                                es="Porque su traza vale 2 y su determinante vale +1 en el plano real",
                                en="Because its trace equals 2 and its determinant equals +1 in the real plane",
                            ),
                        ],
                        poe_predict_correct=0,
                        goal=BiText(
                            es="Carga el preset 'Hadamard sobre |+⟩ y |1⟩' y ejecuta el análisis matricial para confirmar que la matriz es a la vez Unitaria y Hermítica.",
                            en="Load the 'Hadamard on |+⟩ and |1⟩' preset and run the matrix analyzer to verify the matrix is both Unitary and Hermitian.",
                        ),
                        verify_kind="linalg_check",
                        verify_params={"require_unitary": True, "require_hermitian": True},
                        explain_prompt=BiText(
                            es="¡Correcto! Cuando una matriz es unitaria (U†U = I) y hermítica (U† = U) a la vez, se cumple U² = I: actúa como su propia inversa.",
                            en="Correct! Whenever a matrix is both unitary (U†U = I) and Hermitian (U† = U), it satisfies U² = I and acts as its own inverse.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-pre0-golden-rule",
                    prompt=BiText(
                        es="Si una transformación lineal 2×2 M envía |0⟩ → |1⟩ y |1⟩ → -|0⟩, ¿cuál es su matriz explícita?",
                        en="If a 2×2 linear map M sends |0⟩ → |1⟩ and |1⟩ → -|0⟩, what is its explicit matrix?",
                    ),
                    options=[
                        BiText(
                            es="[[0, 1], [-1, 0]] (colocando las imágenes en las filas en lugar de las columnas)",
                            en="[[0, 1], [-1, 0]] (placing the output vectors as rows instead of columns)",
                        ),
                        BiText(
                            es="[[0, -1], [1, 0]]",
                            en="[[0, -1], [1, 0]]",
                        ),
                        BiText(
                            es="[[1, 0], [0, -1]]",
                            en="[[1, 0], [0, -1]]",
                        ),
                        BiText(
                            es="[[-1, 0], [0, 1]]",
                            en="[[-1, 0], [0, 1]]",
                        ),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Por la Regla de Oro, columna 0 = M|0⟩ = (0, 1)ᵀ y columna 1 = M|1⟩ = (-1, 0)ᵀ, formando [[0, -1], [1, 0]].",
                        en="By the Golden Column Rule, column 0 = M|0⟩ = (0, 1)ᵀ and column 1 = M|1⟩ = (-1, 0)ᵀ, giving [[0, -1], [1, 0]].",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si aplicamos esa misma matriz M = [[0, -1], [1, 0]] cuatro veces seguidas (M⁴), ¿a qué matriz equivale?",
                        en="Tier 2 · Applying that same matrix M = [[0, -1], [1, 0]] four times in a row (M⁴) equals which matrix?",
                    ),
                    tier2_options=[
                        BiText(
                            es="A la matriz nula 0 porque los signos menos alternos cancelan ambas columnas al cuarto paso",
                            en="The zero matrix 0 because alternating minus signs cancel both columns on the fourth step",
                        ),
                        BiText(
                            es="A -I (menos la identidad), requiriendo ocho aplicaciones para volver al estado inicial",
                            en="-I (negative identity), requiring eight applications to return to the starting state",
                        ),
                        BiText(
                            es="A la identidad I porque M rota 90° en sentido antihorario en cada paso",
                            en="The identity I because M rotates 90° counterclockwise at each step",
                        ),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="M es una rotación de 90° (π/2): |0⟩ → |1⟩ → -|0⟩ → -|1⟩ → |0⟩ tras 4 pasos.",
                        en="M is a 90° (π/2) rotation: |0⟩ → |1⟩ → -|0⟩ → -|1⟩ → |0⟩ after 4 steps.",
                    ),
                ),
                QuizQuestion(
                    id="q2-pre0-noncommute",
                    prompt=BiText(
                        es="¿Qué estado resulta al evaluar la expresión X Z |+⟩, recordando que las matrices actúan de derecha a izquierda?",
                        en="What state results from evaluating X Z |+⟩, remembering that matrices act from right to left?",
                    ),
                    options=[
                        BiText(
                            es="+|+⟩ (sin cambio alguno porque |+⟩ tiene amplitudes iguales en |0⟩ y |1⟩)",
                            en="+|+⟩ (unchanged because |+⟩ has equal amplitudes on |0⟩ and |1⟩)",
                        ),
                        BiText(
                            es="+|-⟩ (Z convierte |+⟩ en |-⟩ y X deja invariante el signo global del estado |-⟩)",
                            en="+|-⟩ (Z turns |+⟩ into |-⟩ and X leaves the global sign of |-⟩ unchanged)",
                        ),
                        BiText(
                            es="-|+⟩ (primero Z mapea |+⟩ en |-⟩ y luego X restaura el signo en el estado |+⟩)",
                            en="-|+⟩ (first Z maps |+⟩ to |-⟩ and then X flips it back into negative |+⟩)",
                        ),
                        BiText(
                            es="-|-⟩ (primero Z envía |+⟩ → |-⟩, y después X envía |-⟩ → -|-⟩)",
                            en="-|-⟩ (first Z maps |+⟩ → |-⟩, and then X maps |-⟩ → -|-⟩)",
                        ),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Actúa primero Z: Z(|0⟩+|1⟩)/√2 = (|0⟩-|1⟩)/√2 = |-⟩. Luego actúa X: X(|0⟩-|1⟩)/√2 = (|1⟩-|0⟩)/√2 = -|-⟩.",
                        en="Z acts first: Z(|0⟩+|1⟩)/√2 = |-⟩. Then X acts: X(|0⟩-|1⟩)/√2 = (|1⟩-|0⟩)/√2 = -|-⟩.",
                    ),
                ),
                QuizQuestion(
                    id="q3-pre0-det-singular",
                    prompt=BiText(
                        es="¿Por qué el proyector P₀ = [[1, 0], [0, 0]] NO puede ser una compuerta cuántica unitaria reversible?",
                        en="Why can the projector P₀ = [[1, 0], [0, 0]] NOT be a reversible unitary quantum gate?",
                    ),
                    options=[
                        BiText(
                            es="Porque tiene determinante 0 y colapsa todo vector |1⟩ al vector nulo, perdiendo información",
                            en="Because it has determinant 0 and crushes |1⟩ to the zero vector, losing information",
                        ),
                        BiText(
                            es="Porque posee únicamente entradas reales 0 y 1 sin ningún coeficiente imaginario ni fase de Euler",
                            en="Because it contains only real entries 0 and 1 without any imaginary coefficient or Euler phase",
                        ),
                        BiText(
                            es="Porque su traza es igual a 1 en lugar de valer 0 como todas las matrices de Pauli",
                            en="Because its trace equals 1 instead of 0 like all Pauli matrices",
                        ),
                        BiText(
                            es="Porque no es hermítica respecto a la transpuesta conjugada estándar en ℂ²",
                            en="Because it fails to be Hermitian under standard conjugate transposition in ℂ²",
                        ),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="det(P₀) = 0 indica que no tiene inversa (P₀|1⟩ = 0 no puede deshacerse), además no conserva la norma.",
                        en="det(P₀) = 0 shows it has no inverse (P₀|1⟩ = 0 cannot be undone) and fails to preserve vector norms.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si verificas la condición de unitariedad P₀† P₀ para P₀ = [[1, 0], [0, 0]], ¿qué matriz obtienes?",
                        en="Tier 2 · Checking unitarity P₀† P₀ for P₀ = [[1, 0], [0, 0]] yields which matrix?",
                    ),
                    tier2_options=[
                        BiText(
                            es="La identidad I₂ = [[1, 0], [0, 1]] al cancelar los ceros de la segunda fila",
                            en="The identity I₂ = [[1, 0], [0, 1]] after canceling the zeros in row 2",
                        ),
                        BiText(
                            es="El propio proyector P₀ ≠ I₂, confirmando idempotencia pero no unitariedad",
                            en="The projector P₀ ≠ I₂ itself, confirming idempotence rather than unitarity",
                        ),
                        BiText(
                            es="La matriz nula 0 porque multiplicar un proyector por su adjunto anula la traza",
                            en="The zero matrix 0 because multiplying a projector by its adjoint cancels the trace",
                        ),
                    ],
                    tier2_correct_index=1,
                    tier2_explanation=BiText(
                        es="P₀† = P₀ y P₀² = P₀ ≠ I₂: los proyectores son hermíticos e idempotentes, jamás unitarios.",
                        en="P₀† = P₀ and P₀² = P₀ ≠ I₂: projectors are Hermitian and idempotent, never unitary.",
                    ),
                ),
                QuizQuestion(
                    id="q4-pre0-trace-cyclic",
                    prompt=BiText(
                        es="Si Tr(A) = 2 y calculas la traza del producto A·B donde A y B son matrices 2×2, ¿cuál afirmación es siempre verdadera?",
                        en="Given 2×2 matrices A and B, which statement about the trace of their product is always true?",
                    ),
                    options=[
                        BiText(
                            es="Tr(AB) siempre es igual al producto aritmético Tr(A)·Tr(B) aunque A y B no conmuten",
                            en="Tr(AB) always equals the scalar product Tr(A)·Tr(B) even when A and B do not commute",
                        ),
                        BiText(
                            es="Tr(AB) = Tr(BA) por propiedad cíclica, incluso cuando AB ≠ BA",
                            en="Tr(AB) = Tr(BA) by cyclic invariance, even when AB ≠ BA",
                        ),
                        BiText(
                            es="Tr(AB) cambia de signo si reemplazamos el orden a BA: Tr(AB) = -Tr(BA)",
                            en="Tr(AB) flips sign when reversing order to BA: Tr(AB) = -Tr(BA)",
                        ),
                        BiText(
                            es="Tr(AB) vale siempre cero si al menos una de las dos matrices es diagonal",
                            en="Tr(AB) is always zero whenever at least one of the two matrices is diagonal",
                        ),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="La traza satisface Tr(AB) = ∑_{i,j} A_{ij} B_{ji} = ∑_{i,j} B_{ji} A_{ij} = Tr(BA) siempre.",
                        en="Trace satisfies Tr(AB) = ∑_{i,j} A_{ij} B_{ji} = ∑_{i,j} B_{ji} A_{ij} = Tr(BA) universally.",
                    ),
                ),
                QuizQuestion(
                    id="q5-pre0-ry-pi",
                    prompt=BiText(
                        es="Sustituyendo θ = π en la matriz de rotación Ry(θ) = [[cos(θ/2), -sin(θ/2)], [sin(θ/2), cos(θ/2)]], ¿qué vector resulta al aplicarla sobre |0⟩?",
                        en="Plugging θ = π into Ry(θ) = [[cos(θ/2), -sin(θ/2)], [sin(θ/2), cos(θ/2)]], what vector results from applying it to |0⟩?",
                    ),
                    options=[
                        BiText(
                            es="El mismo estado |0⟩ porque cos(π) = -1 deja la primera columna intacta sin giro",
                            en="The same state |0⟩ because cos(π) = -1 leaves the first column unrotated",
                        ),
                        BiText(
                            es="El estado |+⟩ = (1/√2, 1/√2)ᵀ tras girar exactamente 45° en el plano",
                            en="The state |+⟩ = (1/√2, 1/√2)ᵀ after rotating exactly 45° in the plane",
                        ),
                        BiText(
                            es="El estado |1⟩ (porque cos(π/2) = 0 y sin(π/2) = 1)",
                            en="The state |1⟩ (because cos(π/2) = 0 and sin(π/2) = 1)",
                        ),
                        BiText(
                            es="El estado -|0⟩ (inversión de fase sobre |0⟩)",
                            en="The state -|0⟩ (phase flip on |0⟩)",
                        ),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="Ry(π) = [[0, -1], [1, 0]], cuya primera columna envía |0⟩ a |1⟩.",
                        en="Ry(π) = [[0, -1], [1, 0]], whose first column maps |0⟩ directly to |1⟩.",
                    ),
                ),
                QuizQuestion(
                    id="q6-pre0-basis-x-op",
                    prompt=BiText(
                        es="Por el teorema HZH = X, si un estado está preparado en |+⟩ y aplicas la compuerta Z, ¿cuál es el resultado exacto?",
                        en="By the identity HZH = X, if a state is prepared in |+⟩ and you apply the Z gate, what is the exact output?",
                    ),
                    options=[
                        BiText(
                            es="|+⟩ porque Z actúa únicamente sobre las amplitudes reales de la base computacional sin afectar superposiciones",
                            en="|+⟩ because Z acts only on computational-basis real amplitudes without affecting superpositions",
                        ),
                        BiText(
                            es="-|+⟩ porque Z multiplica toda la superposición por un factor de fase global -1",
                            en="-|+⟩ because Z multiplies the entire superposition by a global phase factor -1",
                        ),
                        BiText(
                            es="|0⟩ porque Z colapsa la superposición uniforme devolviendo el primer vector estándar",
                            en="|0⟩ because Z collapses the uniform superposition back to the first standard basis vector",
                        ),
                        BiText(
                            es="|-⟩ porque Z actúa como inversor de bit entre |+⟩ y |-⟩",
                            en="|-⟩ because Z acts as a bit-flip between |+⟩ and |-⟩",
                        ),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="Z|+⟩ = Z(|0⟩+|1⟩)/√2 = (|0⟩-|1⟩)/√2 = |-⟩: Z intercambia |+⟩ y |-⟩ exactamente como X intercambia |0⟩ y |1⟩.",
                        en="Z|+⟩ = Z(|0⟩+|1⟩)/√2 = (|0⟩-|1⟩)/√2 = |-⟩: Z swaps |+⟩ and |-⟩ just as X swaps |0⟩ and |1⟩.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · En términos de cambio de base, ¿por qué se cumple H Z H = X?",
                        en="Tier 2 · In terms of basis change, why does H Z H = X hold?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Porque H traduce coordenadas entre {|0⟩, |1⟩} y {|+⟩, |-⟩}, donde Z pasa a ser X",
                            en="Because H translates coordinates between {|0⟩, |1⟩} and {|+⟩, |-⟩}, turning Z into X",
                        ),
                        BiText(
                            es="Porque cualquier par de matrices hermíticas 2×2 cumple siempre A·B·A = X",
                            en="Because any pair of 2×2 Hermitian matrices always satisfies A·B·A = X",
                        ),
                        BiText(
                            es="Porque H y Z conmutan entre sí (HZ = ZH), reduciendo el producto a H² = I",
                            en="Because H and Z commute (HZ = ZH), collapsing the product via H² = I",
                        ),
                    ],
                    tier2_correct_index=0,
                    tier2_explanation=BiText(
                        es="H cambia de base de Z a X (y viceversa porque H⁻¹ = H), convirtiendo la operación Z en X.",
                        en="H changes basis between Z and X (acting as its own inverse), turning Z into X.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-pre0-det-2x2",
                    prompt=BiText(
                        es="Calcula el determinante $\\det(M)$ de la matriz $M = \\begin{{pmatrix}} {a} & {b} \\\\ {c} & {d} \\end{{pmatrix}}$.",
                        en="Compute the determinant $\\det(M)$ of the matrix $M = \\begin{{pmatrix}} {a} & {b} \\\\ {c} & {d} \\end{{pmatrix}}$.",
                    ),
                    unit="",
                    numeric_answer=2.0,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$\\det(M) = ({a})({d}) - ({b})({c})$",
                        en="$\\det(M) = ({a})({d}) - ({b})({c})$",
                    ),
                    explanation=BiText(
                        es="El determinante $2\\times 2$ es $ad - bc = ({a})({d}) - ({b})({c})$.",
                        en="The $2\\times 2$ determinant is $ad - bc = ({a})({d}) - ({b})({c})$.",
                    ),
                    variants=[
                        NumericVariant(params={"a": 3, "b": 2, "c": 2, "d": 2}, numeric_answer=2.0),
                        NumericVariant(params={"a": 1, "b": 4, "c": 2, "d": 3}, numeric_answer=-5.0),
                        NumericVariant(params={"a": 4, "b": 2, "c": 6, "d": 3}, numeric_answer=0.0),
                    ],
                ),
                NumericQuestion(
                    id="num-pre0-basis-x-prob",
                    prompt=BiText(
                        es="Considera el estado normalizado $|\\psi\\rangle = \\frac{{{a}|0\\rangle + ({b})|1\\rangle}}{{\\sqrt{{{d}}}}}$ (con ${a}^2 + ({b})^2 = {d}$). Calcula la probabilidad $P(|+\\rangle) = |\\langle + | \\psi \\rangle|^2$ de medir $|+\\rangle$.",
                        en="Consider the normalized state $|\\psi\\rangle = \\frac{{{a}|0\\rangle + ({b})|1\\rangle}}{{\\sqrt{{{d}}}}}$ (with ${a}^2 + ({b})^2 = {d}$). Compute the probability $P(|+\\rangle) = |\\langle + | \\psi \\rangle|^2$ of measuring $|+\\rangle$.",
                    ),
                    unit="",
                    numeric_answer=0.98,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$P(|+\\rangle) = \\frac{{({a} + ({b}))^2}}{{2 \\cdot {d}}}$",
                        en="$P(|+\\rangle) = \\frac{{({a} + ({b}))^2}}{{2 \\cdot {d}}}$",
                    ),
                    explanation=BiText(
                        es="Cambiando a la base X con $H|\\psi\\rangle$, la amplitud de $|+\\rangle$ es $({a} + ({b})) / \\sqrt{{2 \\cdot {d}}}$, dando $P(+) = ({a} + ({b}))^2 / (2 \\cdot {d})$.",
                        en="Changing to the X-basis via $H|\\psi\\rangle$ gives $|+\\rangle$ amplitude $({a} + ({b})) / \\sqrt{{2 \\cdot {d}}}$, so $P(+) = ({a} + ({b}))^2 / (2 \\cdot {d})$.",
                    ),
                    variants=[
                        NumericVariant(params={"a": 3, "b": 4, "d": 25}, numeric_answer=0.98),
                        NumericVariant(params={"a": 3, "b": -4, "d": 25}, numeric_answer=0.02),
                        NumericVariant(params={"a": 1, "b": 7, "d": 50}, numeric_answer=0.64),
                    ],
                ),
                NumericQuestion(
                    id="num-pre0-ry-prob",
                    prompt=BiText(
                        es="Partiendo de $|0\\rangle$, aplicas la matriz de rotación $R_y({deg}^\\circ) = \\begin{{pmatrix}} \\cos({deg}^\\circ/2) & -\\sin({deg}^\\circ/2) \\\\ \\sin({deg}^\\circ/2) & \\cos({deg}^\\circ/2) \\end{{pmatrix}}$. ¿Cuál es la probabilidad de obtener $|1\\rangle$?",
                        en="Starting from $|0\\rangle$, you apply the rotation matrix $R_y({deg}^\\circ) = \\begin{{pmatrix}} \\cos({deg}^\\circ/2) & -\\sin({deg}^\\circ/2) \\\\ \\sin({deg}^\\circ/2) & \\cos({deg}^\\circ/2) \\end{{pmatrix}}$. What is the probability of observing $|1\\rangle$?",
                    ),
                    unit="",
                    numeric_answer=0.25,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$P(|1\\rangle) = \\sin^2({deg}^\\circ / 2)$",
                        en="$P(|1\\rangle) = \\sin^2({deg}^\\circ / 2)$",
                    ),
                    explanation=BiText(
                        es="La columna 0 de $R_y(\\theta)$ da $\\cos(\\theta/2)|0\\rangle + \\sin(\\theta/2)|1\\rangle$, luego $P(|1\\rangle) = \\sin^2({deg}^\\circ / 2)$.",
                        en="Column 0 of $R_y(\\theta)$ gives $\\cos(\\theta/2)|0\\rangle + \\sin(\\theta/2)|1\\rangle$, so $P(|1\\rangle) = \\sin^2({deg}^\\circ / 2)$.",
                    ),
                    variants=[
                        NumericVariant(params={"deg": 60}, numeric_answer=0.25),
                        NumericVariant(params={"deg": 90}, numeric_answer=0.50),
                        NumericVariant(params={"deg": 120}, numeric_answer=0.75),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="Introduction to Linear Algebra (6th Edition)",
                    authors_or_org="Gilbert Strang (Wellesley-Cambridge Press)",
                    year=2023,
                    url="https://math.mit.edu/~gs/linearalgebra/",
                ),
                Reference(
                    title="Quantum Computation and Quantum Information (Ch. 2: Linear Algebra)",
                    authors_or_org="Michael A. Nielsen & Isaac L. Chuang",
                    year=2010,
                    url="https://www.cambridge.org/9781107002173",
                ),
            ],
            tags=["vectors", "matrices", "golden-column-rule", "hadamard", "basis-change"],
        ),
        Lesson(
            id="pre0-python-numpy-lab",
            track_id="core-pre0",
            order=3,
            title=BiText(
                es="Python Científico y NumPy para Computación Cuántica",
                en="Scientific Python & NumPy for Quantum Computing",
            ),
            summary=BiText(
                es="Complejos nativos 1+2j en Python, arreglos dtype=complex y formas (2,) vs (2,1) vs (2,2), diferencia crítica entre * y @, adjunto .conj().T, trampa np.vdot vs np.dot, np.outer, np.allclose y simulador de Bell 4×4 con np.kron.",
                en="Native Python 1+2j complexes, dtype=complex arrays and (2,) vs (2,1) vs (2,2) shapes, critical difference between * and @, .conj().T adjoint, np.vdot vs np.dot trap, np.outer, np.allclose, and 4×4 Bell simulator with np.kron.",
            ),
            difficulty="beginner",
            estimated_minutes=50,
            prerequisites=["pre0-vectors-matrices"],
            learning_objectives=[
                BiText(
                    es="Manipular complejos nativos en Python (1+2j, .real, .imag, .conjugate(), abs) y construir vectores/matrices NumPy con dtype=complex controlando formas (2,), (2, 1) y (2, 2).",
                    en="Manipulate native Python complex numbers (1+2j, .real, .imag, .conjugate(), abs) and construct dtype=complex NumPy arrays while controlling shapes (2,), (2, 1), and (2, 2).",
                ),
                BiText(
                    es="Evitar errores numéricos silenciosos al distinguir A * B de A @ B, usar .conj().T, elegir np.vdot(phi, psi) frente a np.dot, conjugar np.outer y validar con np.allclose.",
                    en="Prevent silent numerical bugs by distinguishing A * B from A @ B, using .conj().T, choosing np.vdot(phi, psi) over np.dot, conjugating np.outer, and validating with np.allclose.",
                ),
                BiText(
                    es="Ensamblar registros de múltiples qubits y compuertas compuestas mediante np.kron(a, b) para simular un circuito completo de Bell 4×4 en NumPy puro.",
                    en="Assemble multi-qubit statevectors and composite gates via np.kron(a, b) to simulate a full 4×4 Bell circuit in pure NumPy.",
                ),
            ],
            sections=[
                LessonSection(
                    title=BiText(
                        es="1. Complejos Nativos en Python y Disciplina de Formas en NumPy",
                        en="1. Native Python Complex Literals & NumPy Shape Discipline",
                    ),
                    body=BiText(
                        es=(
                            "Python incluye soporte nativo para números complejos sin importar ninguna librería externa, aunque usa la letra `j` de la ingeniería eléctrica en lugar de `i`: `z = 1 + 2j`. "
                            "Dos detalles de sintaxis salvan al principiante de errores frecuentes: siempre debes escribir un coeficiente numérico delante de `j` (escribe `1j`, nunca `j` solo, porque Python buscaría una variable llamada `j`), y las operaciones básicas vienen listas como atributos y métodos: `z.real`, `z.imag`, `z.conjugate()` y `abs(z)` para el módulo $r = \\sqrt{a^2 + b^2}$.\n\n"
                            "Al pasar a vectores y matrices con **NumPy** (`import numpy as np`), la primera regla de supervivencia es especificar siempre `dtype=complex` al crear arreglos: `ket0 = np.array([1, 0], dtype=complex)`. "
                            "Si omites `dtype=complex`, NumPy crea un arreglo de enteros `int64` o flotantes reales `float64`; si luego asignas `1j` en una entrada o construyes un vector real primero, perderás silenciosamente la parte imaginaria o provocarás un `ComplexWarning`.\n\n"
                            "La segunda regla es dominar el atributo `.shape`:\n"
                            "* `(2,)` es un **vector 1D** de 2 elementos (`np.array([1, 0], dtype=complex)`). Es la forma más limpia y habitual para representar kets de 1 qubit en simuladores.\n"
                            "* `(2, 1)` es un **vector columna 2D explícito** (`ket0.reshape(2, 1)`), útil cuando deseas distinguir visualmente un ket `(2, 1)` de un bra `(1, 2)`.\n"
                            "* `(2, 2)` es una **matriz operador** como `H` o `X`.\n\n"
                            "Cuidado con mezclar `(2,)` con `(2, 1)` sin querer: debido a las reglas de *broadcasting* de NumPy, sumar un vector `(2,)` y un vector columna `(2, 1)` produce silenciosamente una **matriz `2×2`** de forma `(2, 2)` en vez de lanzar un error. Revisa siempre `.shape` cuando depures un simulador cuántico.\n\n"
                            "Para trabajar con comodidad y evitar sorpresas de tipos, acostúmbrate a seguir tres hábitos limpios desde la primera línea de código:\n"
                            "1. **Conversión segura**: si recibes una lista o arreglo real `v` desde otro módulo, conviértelo explícitamente con `np.asarray(v, dtype=complex)` antes de aplicar compuertas de fase como $S$ o $R_z(\\theta)$.\n"
                            "2. **Exponencial compleja vectorial**: para fases de Euler sobre ángulos individuales usa `cmath.exp(1j * theta)` (módulo estándar, rápido para escalares), pero para arreglos completos de fases o rotaciones usa `np.exp(1j * angles)`.\n"
                            "3. **Convención de vectores 1D vs 2D**: si mantienes todos tus kets con forma `(2,)` (o `(2**n,)`), entonces `M @ psi` siempre devuelve un vector `(2**n,)`, `np.vdot(phi, psi)` devuelve un escalar puro, y `np.kron(a, b)` concatena sin dimensiones sobrantes.\n\n"
                            "Un error muy frecuente al pasar de ejemplos de juguete a simuladores reales es construir un vector con enteros reales `[1, 0]` y después olvidarse de transformarlo con `.astype(complex)` antes de aplicar una puerta imaginaria como $Y$ o $S$. "
                            "También conviene recordar que `abs(z)` en Python y `np.abs(psi)` en NumPy devuelven el módulo real $r \\ge 0$ de cada entrada, de modo que `np.sum(np.abs(psi) ** 2)` calcula directamente la norma al cuadrado total $\\sum_k |\\psi_k|^2$ sin importar cuántas dimensiones tenga tu registro de qubits. "
                            "Por último, para leer la fase polar de cada amplitud en radianes, utiliza `np.angle(psi)` junto con `np.abs(psi)` y reconstruye cualquier componente con `r * np.exp(1j * theta)`."
                        ),
                        en=(
                            "Python supports complex numbers natively without any external package, using electrical engineering's `j` instead of `i`: `z = 1 + 2j`. "
                            "Two quick syntax rules save beginners from early headaches: always place a numeric coefficient before `j` (write `1j`, never bare `j`, which Python treats as a variable name), and inspect components via `z.real`, `z.imag`, `z.conjugate()`, and `abs(z)` for modulus $r = \\sqrt{a^2 + b^2}$.\n\n"
                            "When stepping into vectors and matrices with **NumPy** (`import numpy as np`), survival rule number one is explicitly declaring `dtype=complex`: `ket0 = np.array([1, 0], dtype=complex)`. "
                            "Leaving out `dtype=complex` creates an `int64` or real `float64` array, which silently discards imaginary parts or raises warnings if you later store complex phases inside it.\n\n"
                            "Survival rule number two is mastering `.shape`:\n"
                            "* `(2,)` is a **1D vector** of 2 entries (`np.array([1, 0], dtype=complex)`), the cleanest representation for 1-qubit kets in simulators.\n"
                            "* `(2, 1)` is an **explicit 2D column vector** (`ket0.reshape(2, 1)`), handy when explicitly separating a `(2, 1)` ket from a `(1, 2)` bra.\n"
                            "* `(2, 2)` is a **2×2 operator matrix** such as `H` or `X`.\n\n"
                            "Watch out for accidentally mixing `(2,)` and `(2, 1)`: NumPy's broadcasting rules silently expand `(2,) + (2, 1)` into a **`(2, 2)` matrix** rather than raising a dimension error! Checking `.shape` early prevents hours of silent bugs.\n\n"
                            "To keep every quantum script clean and predictable from line one, adopt three practical habits:\n"
                            "1. **Safe casting**: whenever you receive a plain list or real array `v` from external code, convert it via `np.asarray(v, dtype=complex)` before applying complex phase gates such as $S$ or $R_z(\\theta)$.\n"
                            "2. **Scalar vs. array Euler phases**: use `cmath.exp(1j * theta)` for single Python scalar phases, and `np.exp(1j * angles)` when computing Euler factors across entire NumPy arrays.\n"
                            "3. **Consistent 1D vs. 2D convention**: sticking consistently to 1D statevectors of shape `(2,)` (or `(2**n,)`) ensures `M @ psi` always yields `(2**n,)`, `np.vdot(phi, psi)` always returns a scalar, and `np.kron(a, b)` stays cleanly 1D.\n\n"
                            "A classic beginner slip when scaling up from toy scripts to real simulators is creating an integer array `[1, 0]` and forgetting `.astype(complex)` before multiplying by an imaginary gate like $Y$ or $S$. "
                            "Remember too that built-in `abs(z)` and NumPy's `np.abs(psi)` return the non-negative real magnitude $r \\ge 0$ of every amplitude, so `np.sum(np.abs(psi) ** 2)` instantly computes the total squared norm $\\sum_k |\\psi_k|^2$ across any number of qubits. "
                            "Finally, whenever you want polar angles in radians across a statevector, call `np.angle(psi)` alongside `np.abs(psi)` and reconstruct entries via `r * np.exp(1j * theta)`."
                        ),
                    ),
                    equations=[
                        r"\text{Python: } z = 1 + 2j \implies |z|^2 = \text{abs}(z)^2 = (z.\text{conjugate}() \cdot z).\text{real}",
                    ],
                    checkpoint=QuizQuestion(
                        id="chk-pre0-numpy-shapes",
                        prompt=BiText(
                            es="En NumPy, tienes `A` de forma (2, 2) y `psi` de forma (2,). ¿Qué calcula la expresión `A * psi` frente a `A @ psi`?",
                            en="In NumPy, you have `A` of shape (2, 2) and `psi` of shape (2,). What does `A * psi` compute compared to `A @ psi`?",
                        ),
                        options=[
                            BiText(
                                es="Ambas expresiones devuelven exactamente el mismo vector resultante de forma (2,) aplicando la transformación lineal",
                                en="Both expressions return the exact same (2,) result vector applying the linear transformation",
                            ),
                            BiText(
                                es="`A * psi` multiplica elemento a elemento por broadcasting devolviendo forma (2, 2); solo `A @ psi` realiza el producto matriz-vector de forma (2,)",
                                en="`A * psi` multiplies elementwise via broadcasting returning shape (2, 2); only `A @ psi` performs matrix-vector multiplication returning shape (2,)",
                            ),
                            BiText(
                                es="`A * psi` calcula automáticamente la transpuesta conjugada antes de multiplicar, mientras `A @ psi` omite la conjugación",
                                en="`A * psi` automatically applies conjugate transposition before multiplying, whereas `A @ psi` omits conjugation",
                            ),
                        ],
                        correct_index=1,
                        explanation=BiText(
                            es="El operador `*` en NumPy es siempre multiplicación entrada por entrada (producto de Hadamard), mientras `@` es el producto matricial estándar.",
                            en="The `*` operator in NumPy is always elementwise multiplication, whereas `@` is standard matrix multiplication.",
                        ),
                        misconception_tag="matrix-elementwise-vs-matmul",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="2. Operador @ vs *, Adjunto .conj().T y la Trampa np.vdot vs np.dot",
                        en="2. @ vs *, Adjoint .conj().T & the np.vdot vs np.dot Trap",
                    ),
                    body=BiText(
                        es=(
                            "Al traducir ecuaciones cuánticas a NumPy hay cuatro convenciones críticas que separan un código sin fallos de un bug casi invisible:\n\n"
                            "1. **Producto matricial `@` frente a elemento-a-elemento `*`**: escribe siempre `H @ X @ ket0` para componer compuertas y aplicar operadores. Usar `H * X` multiplica cada entrada $(j, k)$ por separado ($H_{jk} X_{jk}$) y destruye por completo la multiplicación matricial.\n\n"
                            "2. **Adjunto hermítico (daga) `.conj().T`**: en NumPy, `A.T` únicamente transpone filas por columnas **sin conjugar** los números complejos. Para formar $A^\\dagger$ debes escribir siempre `A.conj().T`. Así verificas si una compuerta es unitaria (`np.allclose(U.conj().T @ U, np.eye(2))`) o hermítica (`np.allclose(H.conj().T, H)`).\n\n"
                            "3. **La trampa `np.vdot(phi, psi)` frente a `np.dot(phi, psi)`**: para dos vectores complejos 1D, `np.dot(phi, psi)` y `phi @ psi` calculan $\\sum_k \\phi_k \\psi_k$ **sin conjugar el primer argumento**. Si ambos vectores son $|+i\\rangle = (1, i)/\\sqrt{2}$, `np.dot` devolvería $(1 + i^2)/2 = 0$ para su propia norma al cuadrado! Usa **siempre** `np.vdot(phi, psi)` (la `v` es de *vector dot* conjugado) o explícitamente `phi.conj() @ psi` para calcular $\\langle \\phi | \\psi \\rangle$.\n\n"
                            "4. **Producto externo `np.outer(psi, phi.conj())` y tolerancia `np.allclose`**: `np.outer(psi, phi)` tampoco conjuga el segundo vector, así que para $|\\psi\\rangle\\langle\\phi|$ escribe `np.outer(psi, phi.conj())`. Y nunca compares resultados con `==` porque $1/\\sqrt{2} \\cdot 1/\\sqrt{2}$ en punto flotante puede dar `0.5000000000000001`; valida siempre con `np.allclose(A, B, atol=1e-8)`.\n\n"
                            "Detengámonos un segundo en otra sutileza importante de `np.vdot`: aunque es perfecta para dos vectores 1D, si por error le pasas dos **matrices `2×2`** `A` y `B`, `np.vdot(A, B)` **aplasta ambas matrices** en vectores de longitud $4$ y devuelve el escalar $\\operatorname{Tr}(A^\\dagger B)$ (el producto interno de Hilbert-Schmidt), ¡nunca el producto matricial `A.conj().T @ B`! "
                            "Por eso la regla mnemotécnica en Python científico es infalible: usa `@` para multiplicar matrices y aplicar compuertas a kets (`U @ psi` o `A.conj().T @ B`), usa `np.vdot(phi, psi)` exclusivamente para solapamientos escalares $\\langle \\phi | \\psi \\rangle$ entre vectores 1D, y usa `np.outer(psi, phi.conj())` para construir proyectores y operadores de rango $1$."
                        ),
                        en=(
                            "When translating quantum equations into NumPy, four critical conventions separate rock-solid code from silent mathematical bugs:\n\n"
                            "1. **Matrix multiply `@` vs. elementwise `*`**: always write `H @ X @ ket0` to compose gates and act on states. Writing `H * X` multiplies entry $(j, k)$ by entry $(j, k)$ ($H_{jk} X_{jk}$) and completely breaks linear composition.\n\n"
                            "2. **Hermitian adjoint (dagger) `.conj().T`**: in NumPy, `A.T` only swaps rows and columns **without conjugating** complex entries. Always write `A.conj().T` for $A^\\dagger$ when testing unitarity (`np.allclose(U.conj().T @ U, np.eye(2))`) or Hermiticity (`np.allclose(H.conj().T, H)`).\n\n"
                            "3. **The `np.vdot(phi, psi)` vs. `np.dot(phi, psi)` trap**: for two complex 1D arrays, `np.dot(phi, psi)` and `phi @ psi` evaluate $\\sum_k \\phi_k \\psi_k$ **without conjugating the first argument**. On $|+i\\rangle = (1, i)/\\sqrt{2}$, `np.dot` absurdly returns $(1 + i^2)/2 = 0$ for the state's own squared norm! Always call `np.vdot(phi, psi)` (which conjugates its first vector) or write `phi.conj() @ psi` for Dirac inner products $\\langle \\phi | \\psi \\rangle$.\n\n"
                            "4. **Outer product `np.outer(psi, phi.conj())` and `np.allclose`**: `np.outer(psi, phi)` does not conjugate `phi` either, so build $|\\psi\\rangle\\langle\\phi|$ with `np.outer(psi, phi.conj())`. Finally, never compare floats with `==`, since $(1/\\sqrt{2})^2$ yields `0.5000000000000001`; always assert with `np.allclose(A, B, atol=1e-8)`.\n\n"
                            "Keep one more subtle behavior of `np.vdot` in mind: while it is ideal for two 1D vectors, if you accidentally pass two **`2×2` matrices** `A` and `B`, `np.vdot(A, B)` **flattens both matrices** into length-$4$ arrays and returns the scalar $\\operatorname{Tr}(A^\\dagger B)$ (the Hilbert-Schmidt inner product), never the matrix product `A.conj().T @ B`! "
                            "A crystal-clear rule of thumb keeps your code bug-free: use `@` for matrix products and gate application (`U @ psi` or `A.conj().T @ B`), use `np.vdot(phi, psi)` solely for scalar overlaps $\\langle \\phi | \\psi \\rangle$ between 1D vectors, and use `np.outer(psi, phi.conj())` for rank-$1$ projectors and operators."
                        ),
                    ),
                    equations=[
                        r"\langle \phi | \psi \rangle \leftrightarrow \texttt{np.vdot(phi, psi)}, \qquad |\psi\rangle\langle\phi| \leftrightarrow \texttt{np.outer(psi, phi.conj())}, \qquad A^\dagger \leftrightarrow \texttt{A.conj().T}",
                    ],
                    code_example=(
                        "import math\n"
                        "import numpy as np\n\n"
                        "ket_plus_i = np.array([1.0, 1j], dtype=complex) / math.sqrt(2.0)\n"
                        "print('Correct <+i|+i> via np.vdot:', round(float(abs(np.vdot(ket_plus_i, ket_plus_i))), 6))\n"
                        "print('Trap np.dot(ket_plus_i, ket_plus_i):', round(float(abs(np.dot(ket_plus_i, ket_plus_i))), 6))\n\n"
                        "H = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex) / math.sqrt(2.0)\n"
                        "S = np.array([[1.0, 0.0], [0.0, 1j]], dtype=complex)\n"
                        "print('S unitary (S^dag S == I)?:', np.allclose(S.conj().T @ S, np.eye(2), atol=1e-8))\n"
                        "print('S Hermitian (S^dag == S)?:', np.allclose(S.conj().T, S, atol=1e-8))\n"
                        "print('H @ H vs H * H equal?:', np.allclose(H @ H, H * H, atol=1e-8))\n"
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-pre0-vdot-trap",
                        prompt=BiText(
                            es="Para un vector complejo `psi = np.array([1, 1j], dtype=complex) / np.sqrt(2)`, ¿qué devuelve `np.dot(psi, psi)` frente a `np.vdot(psi, psi)`?",
                            en="For `psi = np.array([1, 1j], dtype=complex) / np.sqrt(2)`, what does `np.dot(psi, psi)` return compared to `np.vdot(psi, psi)`?",
                        ),
                        options=[
                            BiText(
                                es="`np.dot` devuelve 0.0 (no conjuga `psi`), mientras `np.vdot` devuelve 1.0 (conjuga el primer argumento)",
                                en="`np.dot` returns 0.0 (no conjugation), whereas `np.vdot` returns 1.0 (conjugates first argument)",
                            ),
                            BiText(
                                es="`np.dot` devuelve 1.0 como norma estándar y `np.vdot` devuelve 2.0 duplicando el peso imaginario",
                                en="`np.dot` returns 1.0 as the standard norm while `np.vdot` returns 2.0 by doubling the imaginary weight",
                            ),
                            BiText(
                                es="Ambos devuelven exactamente 1.0 + 0j porque NumPy detecta automáticamente el tipo complex en vectores 1D",
                                en="Both return 1.0 + 0j identically because NumPy automatically detects dtype=complex on 1D arrays",
                            ),
                        ],
                        correct_index=0,
                        explanation=BiText(
                            es="Sin conjugar, (1·1 + i·i)/2 = (1 - 1)/2 = 0.0. `np.vdot` conjuga el primer vector y produce (1·1 + (-i)(i))/2 = 1.0.",
                            en="Without conjugation, (1·1 + i·i)/2 = 0.0. `np.vdot` conjugates its left input and gives (1·1 + (-i)(i))/2 = 1.0.",
                        ),
                        misconception_tag="bra-conjugation",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="3. Producto de Kronecker np.kron y Estructura de Bloques 4×4",
                        en="3. Kronecker Product np.kron & 4×4 Block Structure",
                    ),
                    body=BiText(
                        es=(
                            "Un solo qubit vive en $\\mathbb{C}^2$ (vector de $2$ entradas). ¿Qué dimensión tiene un registro de $2$ qubits, o de $n$ qubits? "
                            "A diferencia de apilar listas clásicas de longitud $2 + 2 = 4$, un sistema cuántico de $n$ qubits necesita **una amplitud compleja por cada cadena binaria posible** de longitud $n$. "
                            "Para $n = 2$ hay $2^2 = 4$ estados base ($|00\\rangle, |01\\rangle, |10\\rangle, |11\\rangle$); para $n = 3$ hay $2^3 = 8$ amplitudes (¡no $2 + 2 + 2 = 6$!); en general, la dimensión crece exponencialmente como $2^n$.\n\n"
                            "La operación algebraica y de NumPy que combina dos sistemas independientes $|a\\rangle \\in \\mathbb{C}^2$ y $|b\\rangle \\in \\mathbb{C}^2$ en el vector producto $|a\\rangle \\otimes |b\\rangle \\in \\mathbb{C}^4$ es el **producto de Kronecker** `np.kron(a, b)`:\n\n"
                            "$$\\begin{pmatrix} a_0 \\\\ a_1 \\end{pmatrix} \\otimes \\begin{pmatrix} b_0 \\\\ b_1 \\end{pmatrix} = \\begin{pmatrix} a_0 b_0 \\\\ a_0 b_1 \\\\ a_1 b_0 \\\\ a_1 b_1 \\end{pmatrix}$$\n\n"
                            "Lo maravilloso de `np.kron` es que funciona exactamente igual para compuertas en paralelo sobre distintos cables: si aplicamos la matriz $A$ sobre el primer qubit y la matriz $B$ sobre el segundo qubit al mismo tiempo, la matriz global $4\\times 4$ es `np.kron(A, B)`. "
                            "Por ejemplo, aplicar Hadamard solo al primer qubit dejando intacto el segundo es `np.kron(H, np.eye(2))`, una matriz $4\\times 4$ formada por cuatro bloques de tamaño $2\\times 2$.\n\n"
                            "Hagamos un ejemplo a mano para sentir la escala y la estructura: calcula $|+\\rangle \\otimes |1\\rangle$, donde $|+\\rangle = \\frac{1}{\\sqrt{2}}(1, 1)^T$ y $|1\\rangle = (0, 1)^T$. "
                            "Multiplicando cada componente de $|+\\rangle$ por el vector entero $|1\\rangle$ obtenemos $\\frac{1}{\\sqrt{2}}(0, 1, 0, 1)^T = \\frac{1}{\\sqrt{2}}(|01\\rangle + |11\\rangle)$. "
                            "También explica por qué simular circuitos cuánticos grandes en un computador clásico choca rápidamente con un **muro exponencial de memoria**: un estado de $30$ qubits en precisión `complex128` ($16$ bytes por entrada) ocupa $2^{30} \\times 16 = 16\\text{ GiB}$ de RAM, y llegar a $50$ qubits requeriría más de $18\\text{ petabytes}$, superando la memoria de cualquier supercomputador ordinario. "
                            "Por eso mismo, un vector genérico de $4$ amplitudes como $\\frac{1}{\\sqrt{2}}(|00\\rangle + |11\\rangle)$ posee grados de libertad entrelazados que ningún par de vectores individuales de $2$ amplitudes puede factorizar.\n\n"
                            "Fíjate también en cómo construir puertas de un solo qubit en registros grandes de $n$ qubits usando identidades: si tienes $3$ qubits y quieres aplicar Pauli-$Z$ únicamente al qubit del medio (índice $1$) dejando los extremos intactos, simplemente encadenas `np.kron(np.eye(2), np.kron(Z, np.eye(2)))` para generar una matriz unitaria de tamaño $8 \\times 8$. "
                            "Observa la regla de dimensiones: cada `np.kron` multiplica el número de filas y de columnas de las matrices participantes, manteniendo la matriz resultante cuadrada de dimensión $2^n \\times 2^n$ y unitaria siempre que cada factor individual sea unitario. "
                            "Incluso puedes verificar en NumPy la ley del producto mixto `(A ⊗ B) @ (C ⊗ D) == (A @ C) ⊗ (B @ D)` en una sola línea usando `np.allclose` para confirmar que aplicar puertas independientes en paralelo conmuta cable por cable."
                        ),
                        en=(
                            "A single qubit lives in $\\mathbb{C}^2$ (a vector with $2$ entries). What is the dimension of a $2$-qubit or $n$-qubit register? "
                            "Unlike concatenating classical lists of length $2 + 2 = 4$, an $n$-qubit quantum register stores **one complex amplitude for every possible $n$-bit string**. "
                            "For $n = 2$ there are $2^2 = 4$ basis states ($|00\\rangle, |01\\rangle, |10\\rangle, |11\\rangle$); for $n = 3$ there are $2^3 = 8$ amplitudes (not $2 + 2 + 2 = 6$!); in general, dimension scales exponentially as $2^n$.\n\n"
                            "The NumPy function that merges two single-qubit states $|a\\rangle \\in \\mathbb{C}^2$ and $|b\\rangle \\in \\mathbb{C}^2$ into $|a\\rangle \\otimes |b\\rangle \\in \\mathbb{C}^4$ is the **Kronecker product** `np.kron(a, b)`:\n\n"
                            "$$\\begin{pmatrix} a_0 \\\\ a_1 \\end{pmatrix} \\otimes \\begin{pmatrix} b_0 \\\\ b_1 \\end{pmatrix} = \\begin{pmatrix} a_0 b_0 \\\\ a_0 b_1 \\\\ a_1 b_0 \\\\ a_1 b_1 \\end{pmatrix}$$\n\n"
                            "Even better, `np.kron` works identically for parallel gates on separate wires: applying $A$ to qubit 0 and $B$ to qubit 1 simultaneously corresponds to the $4\\times 4$ matrix `np.kron(A, B)`. "
                            "For instance, applying Hadamard solely to the first qubit while leaving the second unchanged is `np.kron(H, np.eye(2))`, a $4\\times 4$ matrix built from four $2\\times 2$ blocks.\n\n"
                            "Work out one example by hand to feel the structure: compute $|+\\rangle \\otimes |1\\rangle$, where $|+\\rangle = \\frac{1}{\\sqrt{2}}(1, 1)^T$ and $|1\\rangle = (0, 1)^T$. "
                            "Multiplying each entry of $|+\\rangle$ by the entire vector $|1\\rangle$ yields $\\frac{1}{\\sqrt{2}}(0, 1, 0, 1)^T = \\frac{1}{\\sqrt{2}}(|01\\rangle + |11\\rangle)$. "
                            "This scaling also reveals why classical simulation hits an **exponential memory wall**: storing a $30$-qubit statevector in `complex128` ($16$ bytes per amplitude) consumes $2^{30} \\times 16 = 16\\text{ GiB}$ of RAM, while $50$ qubits would demand over $18\\text{ petabytes}$! "
                            "Furthermore, a general $4$-amplitude vector like $\\frac{1}{\\sqrt{2}}(|00\\rangle + |11\\rangle)$ carries genuinely entangled correlations that cannot be factored back into `np.kron(u, v)` for any pair of $2$-amplitude vectors.\n\n"
                            "Notice too how cleanly single-qubit gates scale to $n$-qubit registers via identity padding: on a $3$-qubit register, applying Pauli-$Z$ solely to the middle qubit (index $1$) while leaving qubits $0$ and $2$ untouched is simply `np.kron(np.eye(2), np.kron(Z, np.eye(2)))`, yielding an $8 \\times 8$ unitary operator. "
                            "Each `np.kron` multiplies row and column counts alike, guaranteeing a square $2^n \\times 2^n$ unitary matrix whenever all individual gate factors are unitary. "
                            "You can even test the mixed-product law `np.kron(A, B) @ np.kron(C, D) == np.kron(A @ C, B @ D)` in a single `np.allclose` assertion to confirm that independent gates on distinct wires compose wire by wire."
                        ),
                    ),
                    equations=[
                        r"\dim(\mathbb{C}^{2^n}) = 2^n, \qquad (a \otimes b)_{2i + j} = a_i b_j, \qquad (A \otimes B)(C \otimes D) = (AC) \otimes (BD)",
                    ],
                    derivation=FormalDerivation(
                        title=BiText(
                            es="Derivación Formal · Biyección de Índices (a ⊗ b)[2i + j] y Estructura en Bloques de A ⊗ B",
                            en="Formal Derivation · Index Bijection (a ⊗ b)[2i + j] & Block Structure of A ⊗ B",
                        ),
                        summary=BiText(
                            es="Por qué el índice lineal 2i + j conecta la numeración binaria |ij⟩ con bloques 2×2 en NumPy y demuestra la ley mixta (A ⊗ B)(C ⊗ D) = (AC) ⊗ (BD).",
                            en="How linear indexing 2i + j links binary labels |ij⟩ to 2×2 NumPy blocks and proves the mixed-product law (A ⊗ B)(C ⊗ D) = (AC) ⊗ (BD).",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Biyección binaria-lineal en 2 qubits", en="Step 1 · Binary-to-linear bijection for 2 qubits"),
                                explanation=BiText(
                                    es="Cada pareja de bits (i, j) con i, j ∈ {0, 1} corresponde al entero único k = 2i + j ∈ {0, 1, 2, 3}.",
                                    en="Each bit pair (i, j) with i, j ∈ {0, 1} maps uniquely to integer index k = 2i + j ∈ {0, 1, 2, 3}.",
                                ),
                                equation=r"|00\rangle \leftrightarrow 0, \quad |01\rangle \leftrightarrow 1, \quad |10\rangle \leftrightarrow 2, \quad |11\rangle \leftrightarrow 3 \implies (a \otimes b)_{2i+j} = a_i b_j",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Estructura en bloques 2×2 de A ⊗ B", en="Step 2 · 2×2 block structure of A ⊗ B"),
                                explanation=BiText(
                                    es="Al multiplicar cada escalar A_{ik} por toda la matriz B (de tamaño 2×2) se forman cuatro bloques de 2×2 en la matriz global 4×4.",
                                    en="Multiplying each scalar entry A_{ik} by the entire 2×2 matrix B produces four 2×2 blocks inside the 4×4 matrix.",
                                ),
                                equation=r"A \otimes B = \begin{pmatrix} A_{00} B & A_{01} B \\ A_{10} B & A_{11} B \end{pmatrix}, \qquad (A \otimes B)_{2i+j,\, 2k+l} = A_{ik} B_{jl}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Ley del producto mixto", en="Step 3 · Mixed-product property"),
                                explanation=BiText(
                                    es="Multiplicando dos matrices por bloques (A ⊗ B) y (C ⊗ D) se separan las sumas sobre k y l de forma independiente.",
                                    en="Multiplying block matrices (A ⊗ B) and (C ⊗ D) factors the sums over k and l independently.",
                                ),
                                equation=r"\sum_{k,l} A_{ik} B_{jl} C_{km} D_{ln} = \left(\sum_k A_{ik} C_{km}\right)\left(\sum_l B_{jl} D_{ln}\right) = (AC)_{im} (BD)_{jn}",
                            ),
                        ],
                        takeaway=BiText(
                            es="La biyección k = 2i + j garantiza que aplicar A sobre el primer qubit y B sobre el segundo mediante np.kron(A, B) actúa independientemente sobre cada cable: (A ⊗ B)(|c⟩ ⊗ |d⟩) = (A|c⟩) ⊗ (B|d⟩).",
                            en="The bijection k = 2i + j guarantees that np.kron(A, B) acts independently on each wire: (A ⊗ B)(|c⟩ ⊗ |d⟩) = (A|c⟩) ⊗ (B|d⟩).",
                        ),
                    ),
                    checkpoint=QuizQuestion(
                        id="chk-pre0-kron-dim",
                        prompt=BiText(
                            es="Si un simulador en NumPy representa el vector de estado puro de un registro de 4 qubits, ¿cuál debe ser el `.shape` de ese vector 1D?",
                            en="If a NumPy simulator stores the pure statevector of a 4-qubit register, what must the `.shape` of that 1D array be?",
                        ),
                        options=[
                            BiText(
                                es="(8,) porque cada qubit aporta 2 coordenadas independientes sumadas linealmente 4 × 2 = 8",
                                en="(8,) because each qubit contributes 2 independent coordinates summed linearly 4 × 2 = 8",
                            ),
                            BiText(
                                es="(4, 4) porque cuatro qubits forman automáticamente una matriz cuadrada sin usar vectores 1D",
                                en="(4, 4) because four qubits automatically form a square matrix rather than a 1D vector",
                            ),
                            BiText(
                                es="(16,) porque un sistema de n = 4 qubits tiene 2⁴ = 16 configuraciones base",
                                en="(16,) because an n = 4 qubit system has 2⁴ = 16 computational basis states",
                            ),
                        ],
                        correct_index=2,
                        explanation=BiText(
                            es="Con n = 4 qubits existen 2⁴ = 16 cadenas binarias de 0000 a 1111, por lo que el vector de amplitudes tiene longitud 16.",
                            en="With n = 4 qubits there are 2⁴ = 16 binary strings from 0000 to 1111, giving an amplitude vector of length 16.",
                        ),
                        misconception_tag="tensor-dimension-2n",
                    ),
                ),
                LessonSection(
                    title=BiText(
                        es="4. Simulador de Circuito de Bell 4×4 en NumPy Puro",
                        en="4. Pure-NumPy 4×4 Bell Circuit Simulator",
                    ),
                    body=BiText(
                        es=(
                            "Ya tienes absolutamente todas las piezas para escribir un simulador cuántico real desde cero en unas pocas líneas de NumPy, sin depender de librerías cuánticas externas. "
                            "Construyamos paso a paso el famoso circuito creador del **par entrelazado de Bell** $|\\Phi^+\\rangle = \\frac{1}{\\sqrt{2}}(|00\\rangle + |11\\rangle)$:\n"
                            "1. **Estado inicial de 2 qubits**: `psi0 = np.kron(ket0, ket0)` genera el vector de longitud $4$ igual a `[1, 0, 0, 0]` representando $|00\\rangle$.\n"
                            "2. **Compuerta Hadamard en el primer qubit**: construimos el operador $4\\times 4$ `H_I = np.kron(H, np.eye(2))`. Al multiplicarlo `psi1 = H_I @ psi0`, obtenemos $\\frac{1}{\\sqrt{2}}(|00\\rangle + |10\\rangle)$ = `[1/√2, 0, 1/√2, 0]`.\n"
                            "3. **Compuerta entrelazadora CNOT (4×4)**: la compuerta CNOT controlada por el primer qubit intercambia los dos últimos índices `|10⟩ ↔ |11⟩` (su columna 2 es $|11\\rangle$ y su columna 3 es $|10\\rangle$!). Multiplicando `bell = CNOT @ psi1` obtenemos `[1/√2, 0, 0, 1/√2]`.\n"
                            "4. **Lectura de probabilidades de Born**: `np.abs(bell) ** 2` arroja `0.5` en `00` y `0.5` en `11`, con `0.0` en `01` y `10`: los dos qubits están perfectamente correlacionados en un estado entrelazado que ya no puede escribirse como `np.kron(u, v)` para ningún par de vectores de 1 qubit.\n\n"
                            "¿Cómo puedes comprobar algebraicamente en dos segundos si un vector de 2 qubits `(c00, c01, c10, c11)` está entrelazado o es separable? "
                            "Si fuera un producto `np.kron(a, b)`, cumpliría $c_{00} c_{11} = (a_0 b_0)(a_1 b_1) = (a_0 b_1)(a_1 b_0) = c_{01} c_{10}$. "
                            "Para nuestro estado de Bell, $c_{00} c_{11} = \\frac{1}{2} \\neq 0 = c_{01} c_{10}$, demostrando matemáticamente el entrelazamiento. "
                            "Ten presente también un detalle práctico al comparar tu simulador en NumPy con frameworks como Qiskit: en libros de texto y en `np.kron(q0, q1)` el primer qubit suele ser el bit más significativo ($|q_0 q_1\\rangle$), mientras Qiskit imprime cadenas en orden *little-endian* ($|q_1 q_0\\rangle$). "
                            "Para los estados simétricos $|\\Phi^+\\rangle$ en `00` y `11` ambos órdenes coinciden, pero si aplicas $X$ solo al qubit $0$, el índice `10` en `np.kron(X @ ket0, ket0)` corresponde a `'01'` en Qiskit. Verificar los cuatro estados de entrada `|00⟩, |01⟩, |10⟩, |11⟩` te da dominio absoluto sobre ambos mundos."
                        ),
                        en=(
                            "You now hold every single building block needed to write a genuine quantum circuit simulator from scratch in pure NumPy, with zero external quantum libraries. "
                            "Let us assemble step by step the iconic circuit that prepares the **Bell entangled pair** $|\\Phi^+\\rangle = \\frac{1}{\\sqrt{2}}(|00\\rangle + |11\\rangle)$:\n"
                            "1. **Initial 2-qubit register**: `psi0 = np.kron(ket0, ket0)` creates the length-$4$ array `[1, 0, 0, 0]` representing $|00\\rangle$.\n"
                            "2. **Hadamard on qubit 0**: assemble the $4\\times 4$ operator `H_I = np.kron(H, np.eye(2))`. Applying `psi1 = H_I @ psi0` yields $\\frac{1}{\\sqrt{2}}(|00\\rangle + |10\\rangle)$ = `[1/√2, 0, 1/√2, 0]`.\n"
                            "3. **Entangling CNOT gate (4×4)**: controlled-NOT with the first qubit as control swaps only the last two basis states `|10⟩ ↔ |11⟩` (by the Golden Column Rule, column 2 is $|11\\rangle$ and column 3 is $|10\\rangle$). Computing `bell = CNOT @ psi1` gives `[1/√2, 0, 0, 1/√2]`.\n"
                            "4. **Born probability readout**: `np.abs(bell) ** 2` yields `0.5` on `00` and `0.5` on `11`, with `0.0` on `01` and `10`: both qubits are maximally correlated in an entangled state that cannot be factored as `np.kron(u, v)` for any single-qubit vectors.\n\n"
                            "How can you test in two seconds whether a 2-qubit vector `(c00, c01, c10, c11)` is separable or entangled? "
                            "Whenever it factors as `np.kron(a, b)`, it must satisfy $c_{00} c_{11} = (a_0 b_0)(a_1 b_1) = (a_0 b_1)(a_1 b_0) = c_{01} c_{10}$. "
                            "For our Bell state, $c_{00} c_{11} = \\frac{1}{2} \\neq 0 = c_{01} c_{10}$, rigorously proving entanglement! "
                            "One final practical note when bridging pure NumPy to Qiskit later: textbooks and `np.kron(q0, q1)` place qubit 0 in the leftmost bit ($|q_0 q_1\\rangle$), whereas Qiskit prints bitstrings in *little-endian* order ($|q_1 q_0\\rangle$). "
                            "For symmetric states like $|\\Phi^+\\rangle$ supported on `00` and `11`, both conventions look identical, whereas applying $X$ solely to qubit 0 puts amplitude at index `10` in `np.kron(X @ ket0, ket0)` versus `'01'` in Qiskit. Tracing all four basis inputs `|00⟩, |01⟩, |10⟩, |11⟩` makes every convention transparent."
                        ),
                    ),
                    equations=[
                        r"|\Phi^+\rangle = \text{CNOT} \cdot (H \otimes I) |00\rangle = \frac{|00\rangle + |11\rangle}{\sqrt{2}}",
                    ],
                    worked_example=WorkedExample(
                        title=BiText(
                            es="Ejemplo Resuelto · Traza Numérica de Circuito 2-Qubits con Fase S y CNOT en NumPy",
                            en="Worked Example · Numerical Trace of a 2-Qubit S + CNOT Circuit in NumPy",
                        ),
                        problem=BiText(
                            es="Simula en NumPy el circuito $(I \\otimes S) \\cdot \\text{CNOT} \\cdot (H \\otimes I)|00\\rangle$, donde $S = \\text{diag}(1, i)$, verifica la norma unitaria con `np.vdot` y calcula las 4 probabilidades de Born.",
                            en="Simulate the circuit $(I \\otimes S) \\cdot \\text{CNOT} \\cdot (H \\otimes I)|00\\rangle$ in NumPy, where $S = \\text{diag}(1, i)$, verify unit norm with `np.vdot`, and compute all 4 Born probabilities.",
                        ),
                        steps=[
                            DerivationStep(
                                label=BiText(es="Paso 1 · Superposición inicial (H ⊗ I)|00⟩", en="Step 1 · Initial superposition (H ⊗ I)|00⟩"),
                                explanation=BiText(
                                    es="Por la propiedad mixta, (H ⊗ I)(|0⟩ ⊗ |0⟩) = (H|0⟩) ⊗ |0⟩ = |+⟩ ⊗ |0⟩.",
                                    en="By the mixed-product property, (H ⊗ I)(|0⟩ ⊗ |0⟩) = (H|0⟩) ⊗ |0⟩ = |+⟩ ⊗ |0⟩.",
                                ),
                                equation=r"|\psi_1\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix}1 \\ 0 \\ 1 \\ 0\end{pmatrix}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 2 · Entrelazamiento mediante CNOT", en="Step 2 · Entangling via CNOT"),
                                explanation=BiText(
                                    es="La matriz 4×4 CNOT intercambia las filas 2 y 3 (|10⟩ y |11⟩), produciendo el estado de Bell |Φ⁺⟩.",
                                    en="The 4×4 CNOT matrix swaps rows 2 and 3 (|10⟩ and |11⟩), yielding the Bell state |Φ⁺⟩.",
                                ),
                                equation=r"|\psi_2\rangle = \text{CNOT}|\psi_1\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix}1 \\ 0 \\ 0 \\ 1\end{pmatrix}",
                            ),
                            DerivationStep(
                                label=BiText(es="Paso 3 · Puerta de fase S en el segundo qubit (I ⊗ S)", en="Step 3 · Phase gate S on the second qubit (I ⊗ S)"),
                                explanation=BiText(
                                    es="I ⊗ S = diag(1, i, 1, i) multiplica |11⟩ por i sin alterar las probabilidades 0.50 en 00 y 0.50 en 11.",
                                    en="I ⊗ S = diag(1, i, 1, i) multiplies |11⟩ by i while keeping probabilities 0.50 on 00 and 0.50 on 11.",
                                ),
                                equation=r"|\psi_3\rangle = (I \otimes S)|\psi_2\rangle = \frac{|00\rangle + i|11\rangle}{\sqrt{2}}",
                            ),
                        ],
                        result=BiText(
                            es="El estado final tiene vector `[1/√2, 0, 0, i/√2]`, norma `np.vdot(psi3, psi3) = 1.0`, y probabilidades `P(00)=0.5, P(01)=0, P(10)=0, P(11)=0.5`.",
                            en="The final statevector is `[1/√2, 0, 0, i/√2]`, norm `np.vdot(psi3, psi3) = 1.0`, and probabilities `P(00)=0.5, P(01)=0, P(10)=0, P(11)=0.5`.",
                        ),
                        verification_code=(
                            "import math\n"
                            "import numpy as np\n\n"
                            "ket0 = np.array([1.0, 0.0], dtype=complex)\n"
                            "H = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex) / math.sqrt(2.0)\n"
                            "S = np.array([[1.0, 0.0], [0.0, 1j]], dtype=complex)\n"
                            "CNOT = np.array([\n"
                            "    [1, 0, 0, 0],\n"
                            "    [0, 1, 0, 0],\n"
                            "    [0, 0, 0, 1],\n"
                            "    [0, 0, 1, 0],\n"
                            "], dtype=complex)\n\n"
                            "psi0 = np.kron(ket0, ket0)\n"
                            "psi1 = np.kron(H, np.eye(2, dtype=complex)) @ psi0\n"
                            "psi2 = CNOT @ psi1\n"
                            "psi3 = np.kron(np.eye(2, dtype=complex), S) @ psi2\n\n"
                            "expected = np.array([1.0, 0.0, 0.0, 1j], dtype=complex) / math.sqrt(2.0)\n"
                            "assert np.allclose(psi3, expected, atol=1e-8)\n"
                            "assert np.isclose(np.vdot(psi3, psi3), 1.0, atol=1e-8)\n"
                            "probs = np.abs(psi3) ** 2\n"
                            "print(f'Norm={abs(np.vdot(psi3, psi3)):.4f}, P(00)={probs[0]:.2f}, P(11)={probs[3]:.2f}')\n"
                        ),
                    ),
                ),
            ],
            lab=LabPreset(
                kind="sandbox",
                preset_id="pre0_numpy_quantum_kit",
                title=BiText(
                    es="Sandbox NumPy · Toolkit Cuántico Puro (Euler, Adjunto y Kronecker)",
                    en="NumPy Sandbox · Pure Quantum Toolkit (Euler, Adjoint & Kronecker)",
                ),
                instructions=BiText(
                    es="Ejecuta el script preconfigurado en el sandbox de Python para comprobar el producto interno complejo con np.vdot, generar el estado de Bell |Φ⁺⟩ mediante np.kron y CNOT 4×4, y graficar sus probabilidades de medición.",
                    en="Run the preloaded Python sandbox script to check complex inner products with np.vdot, build the |Φ⁺⟩ Bell state via np.kron and 4×4 CNOT, and plot its measurement probabilities.",
                ),
                missions=[
                    LabMission(
                        id="mis-pre0-numpy-bell",
                        title=BiText(
                            es="Misión · Simula el Par de Bell 4×4 en NumPy Puro",
                            en="Mission · Simulate the 4×4 Bell Pair in Pure NumPy",
                        ),
                        poe_predict_prompt=BiText(
                            es="Tras ejecutar `prod = np.kron(H @ ket0, ket0)` y `bell = CNOT @ prod`, ¿qué distribución de probabilidades mostrará el gráfico?",
                            en="After running `prod = np.kron(H @ ket0, ket0)` and `bell = CNOT @ prod`, what probability distribution will the bar chart display?",
                        ),
                        poe_predict_options=[
                            BiText(
                                es="Distribución uniforme 0.25 en las cuatro cadenas 00, 01, 10 y 11",
                                en="Uniform 0.25 distribution across all four bitstrings 00, 01, 10, and 11",
                            ),
                            BiText(
                                es="1.00 exclusivamente en 00 por el carácter reversible de la compuerta CNOT",
                                en="1.00 exclusively on 00 due to the reversible action of the CNOT gate",
                            ),
                            BiText(
                                es="0.50 en 00 y 0.50 en 11, con 0.00 en 01 y 10",
                                en="0.50 on 00 and 0.50 on 11, with 0.00 on 01 and 10",
                            ),
                        ],
                        poe_predict_correct=2,
                        goal=BiText(
                            es="Ejecuta la plantilla 'Pre-Fase 0: Toolkit Cuántico Puro en NumPy' en el sandbox hasta observar la confirmación `KRON_BELL_OK` en consola junto al gráfico de barras.",
                            en="Run the 'Pre-Phase 0: Pure NumPy Quantum Toolkit' template in the sandbox until `KRON_BELL_OK` appears in stdout alongside the probability bar chart.",
                        ),
                        verify_kind="sandbox_run",
                        verify_params={"stdout_contains": "KRON_BELL_OK", "require_chart": True},
                        explain_prompt=BiText(
                            es="¡Excelente! Con menos de 15 líneas de NumPy (`np.kron`, `@`, `np.vdot` y `abs()**2`) acabas de construir un simulador cuántico exacto sin cajas negras.",
                            en="Awesome! In under 15 lines of pure NumPy (`np.kron`, `@`, `np.vdot`, and `abs()**2`) you built an exact quantum simulator with zero black boxes.",
                        ),
                    ),
                ],
            ),
            quiz=[
                QuizQuestion(
                    id="q1-pre0-dtype-complex",
                    prompt=BiText(
                        es="¿Qué ocurre en NumPy si defines `v = np.array([1, 0])` sin `dtype=complex` y luego asignas `v[1] = 1j`?",
                        en="What happens in NumPy if you create `v = np.array([1, 0])` without `dtype=complex` and then assign `v[1] = 1j`?",
                    ),
                    options=[
                        BiText(
                            es="NumPy convierte automáticamente todo el arreglo existente a `complex128` sin perder la parte imaginaria",
                            en="NumPy automatically promotes the entire existing array to `complex128` without losing the imaginary part",
                        ),
                        BiText(
                            es="NumPy falla al convertir complejo a entero (TypeError) o descarta la parte imaginaria si era float64",
                            en="NumPy raises a TypeError converting complex to int, or silently drops the imaginary part on float64",
                        ),
                        BiText(
                            es="NumPy almacena `1j` como el entero real `1` duplicando la probabilidad total del vector",
                            en="NumPy stores `1j` as the real integer `1`, doubling the vector's total probability",
                        ),
                        BiText(
                            es="El arreglo pasa automáticamente de forma `(2,)` a `(2, 2)` para alojar la parte real e imaginaria",
                            en="The array automatically reshapes from `(2,)` to `(2, 2)` to store real and imaginary parts",
                        ),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Un arreglo creado con `[1, 0]` tiene `dtype=int64`; asignarle un complejo lanza `TypeError` (o trunca la parte imaginaria en `float64`). Por eso siempre indicamos `dtype=complex`.",
                        en="An array created from `[1, 0]` defaults to `int64`; assigning a complex value raises `TypeError` (or casts away the imaginary part in `float64`). Always specify `dtype=complex`.",
                    ),
                ),
                QuizQuestion(
                    id="q2-pre0-matmul-star",
                    prompt=BiText(
                        es="Tienes `H` y `X` como arreglos NumPy `(2, 2)`. ¿Qué calcula `H * X` en lugar de `H @ X`?",
                        en="Given `(2, 2)` NumPy arrays `H` and `X`, what does `H * X` compute instead of `H @ X`?",
                    ),
                    options=[
                        BiText(
                            es="Calcula el producto tensorial de Kronecker produciendo un operador de forma `(4, 4)`",
                            en="It computes the Kronecker tensor product returning an operator of shape `(4, 4)`",
                        ),
                        BiText(
                            es="Calcula el producto matricial estándar igual que `@`, pero únicamente para matrices unitarias cuadradas",
                            en="It computes standard matrix multiplication like `@`, restricted to square unitary matrices",
                        ),
                        BiText(
                            es="Multiplica entrada por entrada H_{jk}·X_{jk}, rompiendo la composición de compuertas",
                            en="It multiplies entry by entry H_{jk}·X_{jk}, breaking gate composition",
                        ),
                        BiText(
                            es="Evalúa automáticamente `H.conj().T @ X` aplicando el adjunto hermítico al primer factor",
                            en="It automatically evaluates `H.conj().T @ X`, applying the Hermitian adjoint to the left factor",
                        ),
                    ],
                    correct_index=2,
                    explanation=BiText(
                        es="En NumPy `*` es producto elemento a elemento (`[[0, 1/√2], [1/√2, 0]]`), mientras que `H @ X` es la multiplicación matricial real.",
                        en="In NumPy `*` is elementwise multiplication (`[[0, 1/√2], [1/√2, 0]]`), whereas `H @ X` is true matrix multiplication.",
                    ),
                    misconception_tag="matrix-elementwise-vs-matmul",
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si aplicas `H * ket0` con `H.shape == (2, 2)` y `ket0.shape == (2,)`, ¿qué forma errónea produce el broadcasting de NumPy?",
                        en="Tier 2 · If you run `H * ket0` with `H.shape == (2, 2)` and `ket0.shape == (2,)`, what unintended shape does NumPy broadcasting produce?",
                    ),
                    tier2_options=[
                        BiText(
                            es="Forma `(2,)` igual a la esperada, aunque con entradas invertidas respecto al vector original",
                            en="Shape `(2,)` as expected, though with reversed entries relative to the original vector",
                        ),
                        BiText(
                            es="Forma `(4,)` equivalente a concatenar ambas columnas de `H` una detrás de otra",
                            en="Shape `(4,)` equivalent to flattening both columns of `H` back to back",
                        ),
                        BiText(
                            es="Forma `(2, 2)` en lugar de un vector de estado `(2,)`",
                            en="Shape `(2, 2)` instead of a `(2,)` statevector",
                        ),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="NumPy estira `ket0` por filas devolviendo una matriz `(2, 2)` en lugar de aplicar el operador como `H @ ket0`.",
                        en="NumPy broadcasts `ket0` across rows and returns a `(2, 2)` matrix instead of applying the gate via `H @ ket0`.",
                    ),
                ),
                QuizQuestion(
                    id="q3-pre0-adjoint-outer",
                    prompt=BiText(
                        es="¿Cuál es la forma correcta en NumPy de construir el proyector hermítico |ψ⟩⟨ψ| para un vector 1D complejo `psi`?",
                        en="What is the correct NumPy expression to build the Hermitian projector |ψ⟩⟨ψ| for a complex 1D vector `psi`?",
                    ),
                    options=[
                        BiText(
                            es="`np.outer(psi, psi)` (el método `outer` conjuga el segundo vector automáticamente)",
                            en="`np.outer(psi, psi)` (`outer` automatically conjugates its second argument)",
                        ),
                        BiText(
                            es="`np.vdot(psi, psi)` (devuelve la matriz proyectora 2×2 sobre el estado normalizado)",
                            en="`np.vdot(psi, psi)` (returns the 2×2 projector matrix onto the normalized state)",
                        ),
                        BiText(
                            es="`psi.T @ psi` (en arreglos 1D, `.T` convierte el vector columna en bra fila conjugado)",
                            en="`psi.T @ psi` (on 1D arrays, `.T` turns a column ket into a conjugated row bra)",
                        ),
                        BiText(
                            es="`np.outer(psi, psi.conj())` (conjugando explícitamente el bra derecho)",
                            en="`np.outer(psi, psi.conj())` (explicitly conjugating the right-hand bra)",
                        ),
                    ],
                    correct_index=3,
                    explanation=BiText(
                        es="`np.outer(a, b)` calcula a·bᵀ sin conjugar b, por lo que debemos pasar `psi.conj()` como segundo argumento.",
                        en="`np.outer(a, b)` computes a·bᵀ without conjugating b, so we must pass `psi.conj()` as the second argument.",
                    ),
                    misconception_tag="bra-conjugation",
                ),
                QuizQuestion(
                    id="q4-pre0-allclose",
                    prompt=BiText(
                        es="Al verificar `H @ H == np.eye(2)` en Python, puede aparecer `False` en alguna entrada. ¿Por qué ocurre y cómo se comprueba correctamente?",
                        en="When testing `H @ H == np.eye(2)` in Python, some entries may evaluate to `False`. Why does this happen and how should you test it?",
                    ),
                    options=[
                        BiText(
                            es="Por error de redondeo en punto flotante IEEE-754 (e.g. 0.9999999999999999); se usa `np.allclose(H @ H, np.eye(2), atol=1e-8)`",
                            en="Due to IEEE-754 floating-point rounding (e.g. 0.9999999999999999); use `np.allclose(H @ H, np.eye(2), atol=1e-8)`",
                        ),
                        BiText(
                            es="Porque la matriz de Hadamard no es exactamente su propia inversa cuando se define con `dtype=complex`",
                            en="Because the Hadamard matrix is not strictly its own inverse once declared with `dtype=complex`",
                        ),
                        BiText(
                            es="Porque el operador `==` compara únicamente las dimensiones `.shape` de las matrices y no sus valores numéricos",
                            en="Because `==` only compares `.shape` dimensions of arrays rather than their numerical entries",
                        ),
                        BiText(
                            es="Porque `np.eye(2)` crea números complejos puros mientras `H @ H` devuelve enteros redondeados",
                            en="Because `np.eye(2)` creates pure complex values whereas `H @ H` returns rounded integers",
                        ),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="`(1/sqrt(2))**2 * 2` en binario IEEE-754 tiene un residuo de ~10⁻¹⁶; `np.allclose` permite tolerancia numérica controlada.",
                        en="`(1/sqrt(2))**2 * 2` in IEEE-754 floating point leaves ~10⁻¹⁶ rounding dust; `np.allclose` checks equality within tolerance.",
                    ),
                ),
                QuizQuestion(
                    id="q5-pre0-kron-order",
                    prompt=BiText(
                        es="Si `ket0 = np.array([1, 0])` y `ket1 = np.array([0, 1])`, ¿qué vector resulta de `np.kron(ket1, ket0)`?",
                        en="If `ket0 = np.array([1, 0])` and `ket1 = np.array([0, 1])`, which vector results from `np.kron(ket1, ket0)`?",
                    ),
                    options=[
                        BiText(
                            es="`[0, 1, 0, 0]` (estado |01⟩, porque el primer bit en `np.kron` ocupa la posición menos significativa)",
                            en="`[0, 1, 0, 0]` (state |01⟩, because the first argument to `np.kron` sits in the least-significant slot)",
                        ),
                        BiText(
                            es="`[0, 0, 1, 0]` (estado |10⟩, índice 2 = 2·1 + 0)",
                            en="`[0, 0, 1, 0]` (state |10⟩, index 2 = 2·1 + 0)",
                        ),
                        BiText(
                            es="`[0, 0, 0, 1]` (estado |11⟩ al multiplicar dos vectores distintos de |0⟩)",
                            en="`[0, 0, 0, 1]` (state |11⟩ whenever multiplying non-zero kets)",
                        ),
                        BiText(
                            es="`[1, 0, 1, 0]` (concatenación directa de ambos vectores de 1 qubit)",
                            en="`[1, 0, 1, 0]` (direct concatenation of both 1-qubit vectors)",
                        ),
                    ],
                    correct_index=1,
                    explanation=BiText(
                        es="Con `a = [0, 1]` y `b = [1, 0]`, la regla `a[i]*b[j]` da `a[1]*b[0] = 1` en el índice `2*1 + 0 = 2`, es decir `[0, 0, 1, 0]`.",
                        en="With `a = [0, 1]` and `b = [1, 0]`, `a[i]*b[j]` equals `1` at index `2*1 + 0 = 2`, producing `[0, 0, 1, 0]`.",
                    ),
                    tier2_prompt=BiText(
                        es="Nivel 2 · Si aumentamos de 2 qubits a 5 qubits usando `np.kron` encadenado, ¿cuántos elementos complejos tendrá el vector de estado resultante?",
                        en="Tier 2 · Scaling from 2 qubits to 5 qubits with chained `np.kron` produces a statevector with how many complex entries?",
                    ),
                    tier2_options=[
                        BiText(
                            es="10 elementos complejos (2 entradas por cada uno de los 5 qubits independientes)",
                            en="10 complex entries (2 entries per qubit across 5 independent wires)",
                        ),
                        BiText(
                            es="25 elementos complejos (5 × 5 entradas por la simetría cuadrática del producto)",
                            en="25 complex entries (5 × 5 entries from quadratic tensor scaling)",
                        ),
                        BiText(
                            es="32 elementos complejos (2⁵ por el crecimiento exponencial del producto tensorial)",
                            en="32 complex entries (2⁵ from exponential tensor-product scaling)",
                        ),
                    ],
                    tier2_correct_index=2,
                    tier2_explanation=BiText(
                        es="Cada qubit adicional multiplica la dimensión por 2: 2⁵ = 32 amplitudes complejas.",
                        en="Each extra qubit multiplies statevector dimension by 2: 2⁵ = 32 complex amplitudes.",
                    ),
                ),
                QuizQuestion(
                    id="q6-pre0-bell-entangle",
                    prompt=BiText(
                        es="En el simulador de Bell en NumPy `CNOT @ np.kron(H, np.eye(2)) @ np.kron(ket0, ket0)`, ¿qué efecto tiene `CNOT` sobre `|10⟩`?",
                        en="In the NumPy Bell simulator `CNOT @ np.kron(H, np.eye(2)) @ np.kron(ket0, ket0)`, what does `CNOT` do to `|10⟩`?",
                    ),
                    options=[
                        BiText(
                            es="Invierte el segundo qubit solo cuando el primero es 1, transformando |10⟩ en |11⟩",
                            en="Flips the second qubit only when the first is 1, mapping |10⟩ to |11⟩",
                        ),
                        BiText(
                            es="Aplica Hadamard sobre ambos qubits simultáneamente generando una superposición uniforme de 4 estados",
                            en="Applies Hadamard to both qubits simultaneously to create a uniform 4-state superposition",
                        ),
                        BiText(
                            es="Multiplica la componente |10⟩ por la fase negativa -1 sin modificar su bitstring",
                            en="Multiplies the |10⟩ component by phase -1 without altering its bitstring",
                        ),
                        BiText(
                            es="Devuelve |00⟩ reiniciando el primer qubit a cero tras la superposición",
                            en="Maps it back to |00⟩, resetting the first qubit after superposition",
                        ),
                    ],
                    correct_index=0,
                    explanation=BiText(
                        es="CNOT deja intactos |00⟩ y |01⟩ e intercambia |10⟩ ↔ |11⟩, convirtiendo (|00⟩+|10⟩)/√2 en (|00⟩+|11⟩)/√2.",
                        en="CNOT leaves |00⟩ and |01⟩ untouched while swapping |10⟩ ↔ |11⟩, turning (|00⟩+|10⟩)/√2 into (|00⟩+|11⟩)/√2.",
                    ),
                ),
            ],
            problem_set=[
                NumericQuestion(
                    id="num-pre0-kron-index",
                    prompt=BiText(
                        es="Dados $a = ({a0}, {a1})^T$ y $b = ({b0}, {b1})^T$, calcula el valor exacto del elemento de índice $2$ (correspondiente a $|10\\rangle$) en el producto de Kronecker `np.kron(a, b)`.",
                        en="Given $a = ({a0}, {a1})^T$ and $b = ({b0}, {b1})^T$, compute the exact value at index $2$ (the $|10\\rangle$ entry) of `np.kron(a, b)`.",
                    ),
                    unit="",
                    numeric_answer=0.40,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="`(np.kron(a, b))[2] = a[1] * b[0] = ({a1}) * ({b0})`",
                        en="`(np.kron(a, b))[2] = a[1] * b[0] = ({a1}) * ({b0})`",
                    ),
                    explanation=BiText(
                        es="Por la biyección $(a \\otimes b)_{{2i+j}} = a_i b_j$, el índice $2 = 2(1) + 0$ vale $a[1] \\cdot b[0] = ({a1})({b0})$.",
                        en="By the indexing rule $(a \\otimes b)_{{2i+j}} = a_i b_j$, index $2 = 2(1) + 0$ equals $a[1] \\cdot b[0] = ({a1})({b0})$.",
                    ),
                    variants=[
                        NumericVariant(params={"a0": 0.6, "a1": 0.8, "b0": 0.5, "b1": -0.5}, numeric_answer=0.40),
                        NumericVariant(params={"a0": 0.8, "a1": -0.6, "b0": 0.5, "b1": 0.5}, numeric_answer=-0.30),
                        NumericVariant(params={"a0": 0.0, "a1": 0.5, "b0": 0.8, "b1": 0.6}, numeric_answer=0.40),
                    ],
                ),
                NumericQuestion(
                    id="num-pre0-hilbert-dim",
                    prompt=BiText(
                        es="¿Cuántos números complejos almacena el vector de estado 1D en NumPy para simular exactamente un registro puro de `{n}` qubits?",
                        en="How many complex entries does a 1D NumPy statevector store to simulate a pure `{n}`-qubit register exactly?",
                    ),
                    unit="",
                    numeric_answer=16.0,
                    tolerance=0.01,
                    formula_hint=BiText(
                        es="$\\dim = 2^{{{n}}}$",
                        en="$\\dim = 2^{{{n}}}$",
                    ),
                    explanation=BiText(
                        es="El producto tensorial de `{n}` qubits tiene $2^{{{n}}}$ amplitudes complejas, una por cada bitstring posible.",
                        en="The tensor product of `{n}` qubits requires $2^{{{n}}}$ complex amplitudes, one per bitstring.",
                    ),
                    misconception_tag="tensor-dimension-2n",
                    variants=[
                        NumericVariant(params={"n": 4}, numeric_answer=16.0),
                        NumericVariant(params={"n": 6}, numeric_answer=64.0),
                        NumericVariant(params={"n": 8}, numeric_answer=256.0),
                    ],
                ),
                NumericQuestion(
                    id="num-pre0-vdot-prob",
                    prompt=BiText(
                        es="Sean $\\phi = \\frac{{1}}{{\\sqrt{{2}}}}(1, i)^T$ y $\\psi = \\frac{{1}}{{\\sqrt{{{d}}}}}({a}, {b}i)^T$ en NumPy. Calcula el valor real `abs(np.vdot(phi, psi))**2`.",
                        en="Let $\\phi = \\frac{{1}}{{\\sqrt{{2}}}}(1, i)^T$ and $\\psi = \\frac{{1}}{{\\sqrt{{{d}}}}}({a}, {b}i)^T$ in NumPy. Compute the real value `abs(np.vdot(phi, psi))**2`.",
                    ),
                    unit="",
                    numeric_answer=1.00,
                    tolerance=0.005,
                    formula_hint=BiText(
                        es="$|\\langle \\phi | \\psi \\rangle|^2 = \\frac{{({a} + ({b}))^2}}{{2 \\cdot {d}}}$",
                        en="$|\\langle \\phi | \\psi \\rangle|^2 = \\frac{{({a} + ({b}))^2}}{{2 \\cdot {d}}}$",
                    ),
                    explanation=BiText(
                        es="Como `np.vdot` conjuga el primer vector a $(1, -i)/\\sqrt{{2}}$, el producto interno vale $({a} + (-i)({b}i))/\\sqrt{{2\\cdot {d}}} = ({a} + ({b}))/\\sqrt{{2\\cdot {d}}}$, cuyo módulo al cuadrado es $({a} + ({b}))^2 / (2 \\cdot {d})$.",
                        en="Since `np.vdot` conjugates the first vector to $(1, -i)/\\sqrt{{2}}$, the overlap equals $({a} + (-i)({b}i))/\\sqrt{{2\\cdot {d}}} = ({a} + ({b}))/\\sqrt{{2\\cdot {d}}}$, squaring to $({a} + ({b}))^2 / (2 \\cdot {d})$.",
                    ),
                    misconception_tag="bra-conjugation",
                    variants=[
                        NumericVariant(params={"a": 1, "b": 1, "d": 2}, numeric_answer=1.00),
                        NumericVariant(params={"a": 3, "b": 1, "d": 10}, numeric_answer=0.80),
                        NumericVariant(params={"a": 1, "b": -1, "d": 2}, numeric_answer=0.00),
                    ],
                ),
            ],
            references=[
                Reference(
                    title="NumPy Official Documentation: Linear Algebra & Broadcasting",
                    authors_or_org="NumPy Contributors",
                    year=2025,
                    url="https://numpy.org/doc/stable/reference/routines.linalg.html",
                ),
                Reference(
                    title="Python Documentation: Built-in Complex Numbers & cmath",
                    authors_or_org="Python Software Foundation",
                    year=2025,
                    url="https://docs.python.org/3/library/cmath.html",
                ),
            ],
            tags=["python", "numpy", "vdot", "kronecker", "bell-simulator"],
        ),
    ],
)
