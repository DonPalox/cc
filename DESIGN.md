# QuantaAtlas: Dirección de Diseño (Cuaderno de Laboratorio)

QuantaAtlas es una academia interactiva bilingüe (ES / EN) de computación cuántica: lecciones largas con matemática (KaTeX), código Qiskit, laboratorios interactivos (Bloch, circuitos, QEC) y un radar de investigación. El usuario pasa tiempo **leyendo, derivando y experimentando**, no recorriendo una landing promocional.

## Lectura de diseño y diales (`Part 3: Liveliness Toolkit`)

- **Design Read:**
  > Reading this as: `academic curriculum and interactive textbook` for `self-learners and university students`, in a `scientific editorial notebook` style, dial `ENERGY 1 / RHYTHM 2 / MOTION 1`.
- **Diales:** `ENERGY 1` (calmo y enfocado en lectura) / `RHYTHM 2` (consistente con pausas estructurales entre secciones) / `MOTION 1` (solo estados hover/focus).

## Paleta: Papel Cálido (Modo Claro) y Tinta Nocturna (Modo Oscuro)

Ambos modos están disponibles con un clic desde el botón **Claro / Oscuro** en la barra superior (`TopNav`) o con la opción **Sistema / Claro / Oscuro** en **Configuración**, cumpliendo contraste WCAG AA (`>= 4.5:1`) en los 38 pares de color/superficie.

| Token | Modo Claro (Papel cálido) | Modo Oscuro (Cuaderno nocturno) | Función |
|---|---|---|---|
| `--bg` | `#f6f3ec` | `#16140f` | Papel de fondo de la página |
| `--surface` | `#fffdf8` | `#1e1b15` | Superficie de paneles, tablas y diálogos |
| `--surface-alt` | `#efeae0` | `#27231c` | Controles secundarios, cabeceras de tabla y bloques de apoyo |
| `--surface-code` | `#f1ede4` | `#121009` | Bloques de código, IDE CodeMirror y lienzos de simulación |
| `--text` | `#1d1b17` | `#ece6d8` | Tinta principal de lectura |
| `--text-muted` | `#5a554b` | `#aba393` | Metadatos, subtítulos y etiquetas secundarias |
| `--accent` | `#1f4a7a` | `#93b4e6` | Único acento deliberado (azul tinta): acción principal, pestaña activa y progreso |
| `--on-accent` | `#ffffff` | `#10151d` | Texto sobre botones y etiquetas con fondo `--accent` |
| `--success` | `#2e6a39` | `#8fcb9c` | Estado semántico de aprobación (grader, QBER seguro, unitaria) |
| `--danger` | `#a3301d` | `#f0a090` | Estado semántico de error o fallo |
| `--warning` | `#7d5300` | `#e2b860` | Estado semántico de advertencia o alerta de radar |

## Tipografía

- **Lectura y titulares (`--font-sans`, `--font-display`):** `Source Serif 4` (tamaño óptico `8..60`). Diseñada para lectura larga en pantalla y armonizada con la tipografía matemática de KaTeX.
- **Controles e interfaz (`--font-ui`):** `Source Sans 3`. Compañera humanista de la misma superfamilia para botones, pestañas, filtros y tablas.
- **Código y lecturas numéricas (`--font-mono`):** `Source Code Pro`. Monoespaciada de la misma superfamilia para Qiskit, Stim y estados cuánticos.

## Decisiones clave (`R-31`)

| Decisión | Razón en una línea |
|---|---|
| **Un solo color de acento (`--accent`)** | Marca la acción principal, la vista activa y el progreso sin competir con los estados semánticos de los simuladores. |
| **Modo claro y modo oscuro de primer nivel (`R-21`, `R-34`)** | El estudio largo ocurre de día (papel cálido que evita el encandilamiento del `#ffffff` puro) y de noche (tinta oscura cálida `#16140f` sin negro OLED duro), con interruptor directo en la barra superior. |
| **Capítulos con filete superior en lugar de tarjetas flotantes (`R-12`, `R-14`)** | Las fases del currículo se presentan como capítulos de un libro con un filete superior de 2 px (`border-top: 2px solid var(--text)`) y sin sombras. |
| **Motivo de identidad `§ N` y versalitas (`Part 3 Levers`)** | Cada fase lleva el signo de sección `§` delante de su número (`§ 0`, `§ 1`...) y etiquetas en `all-small-caps`, dando voz de libro científico. |
| **Ecuaciones enmarcadas con filetes horizontales** | `.equation-box` centra la ecuación con filetes superior e inferior finos (`border-block: 1px solid var(--border)`), como en una publicación académica. |
| **Sin logo inventado (`R-23`)** | La marca en la barra superior usa únicamente el nombre `QuantaAtlas` en `Source Serif 4` negrita. |
| **Sin blur en la barra superior (`R-10`)** | La barra superior es sólida (`background: var(--surface)`); `backdrop-filter` se reserva solo para el fondo de los diálogos modales. |
| **Cero guiones largos `—` (`R-02`)** | Todos los textos e interpolaciones usan dos puntos, comas, puntos o guiones cortos en celdas vacías. |
