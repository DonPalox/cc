# qmigrate ⚛️

> **Herramienta determinista de migración y verificación automática de código cuántico desde Qiskit <1.0 a Qiskit 1.x / 2.x.**

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Qiskit 2.x](https://img.shields.io/badge/qiskit-2.5+-6929C4.svg)](https://qiskit.org/)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-green.svg)](https://opensource.org/licenses/Apache-2.0)

---

## 📌 El problema que resuelve

Con la llegada de **Qiskit 1.0** y **Qiskit 2.0**, IBM introdujo rupturas mayores de retrocompatibilidad arquitectónica:
- Eliminación de la función central `qiskit.execute()` y de `qiskit.assemble()`.
- Separación de `qiskit.Aer` y `qiskit.BasicAer` hacia paquetes independientes (`qiskit-aer`).
- Eliminación de métodos de compuertas ampliamente usados en libros y tutoriales (`qc.cnot()`, `qc.toffoli()`, `qc.fredkin()`, `qc.u1()`, `qc.u2()`, `qc.cu3()`, `qc.qasm()`).
- Eliminación de la sintaxis clásica condicional `.c_if(...)` en favor de bloques de control de flujo `with qc.if_test(...):`.
- Desaparición y reorganización de módulos enteros (`qiskit.tools.visualization`, `qiskit.extensions`, `qiskit.opflow`, `qiskit.pulse`, `qiskit.algorithms`).

### La limitación de las herramientas existentes
La herramienta oficial de IBM, `flake8-qiskit-migration`, **únicamente detecta importaciones eliminadas y no reescribe una sola línea de código**. Miles de repositorios académicos, tutoriales, libros y notebooks de computación cuántica quedaron rotos sin una solución automática disponible.

**`qmigrate`** llena este vacío: realiza una **reescritura determinista y segura** mediante árboles de sintaxis concreta (`libcst`), preservando comentarios, indentación y formato, con soporte completo para scripts `.py` y notebooks `.ipynb`, e incluye un **motor de verificación en tiempo de ejecución**.

---

## 🚀 Características principales

1. **Reescritura determinista con LibCST:**
   - No alucina código: opera con reglas exactas probadas empíricamente sobre Qiskit 2.x.
   - Conserva los comentarios originales y la indentación del desarrollador.

2. **Migración inteligente de `execute()`:**
   - Separa automáticamente argumentos de compilación (`optimization_level`, `seed_transpiler`, `coupling_map`, `basis_gates`) y argumentos de ejecución (`shots`, `memory`, `seed_simulator`).
   - Transforma `execute(qc, backend, shots=1000, optimization_level=2)` en:
     ```python
     backend.run(transpile(qc, backend, optimization_level=2), shots=1000)
     ```

3. **Soporte nativo para Jupyter Notebooks (`.ipynb`):**
   - Análisis multi-celda: rastrea importaciones y definiciones a lo largo de todas las celdas del notebook.
   - Protección de magics de IPython (`%matplotlib inline`, etc.).
   - Limpieza automática de salidas antiguas asociadas a código modificado.

4. **Motor de verificación dual (Dual-Environment Runtime Verification):**
   - Comprueba que el código migrado ejecuta exitosamente en el entorno moderno de Qiskit.
   - Si existe un entorno legacy (ej. `.legacy-venv`), valida que el código original funcionaba en Qiskit 0.x y certifica que el fix es 100% efectivo.

---

## 🛠️ Instalación y Requisitos

Requiere Python `>=3.10` y se recomienda el uso de `uv`:

```bash
# Clonar o situarse en el repositorio
cd cc

# Con uv (recomendado)
uv sync

# O con pip
pip install -e .
```

---

## 💻 Uso por Línea de Comandos (CLI)

### 1. Escanear un archivo, carpeta o notebook (`scan` o `check`)
Analiza código en busca de patrones legacy de Qiskit e indica los paquetes necesarios a instalar:
```bash
qmigrate scan examples/
# o para un archivo individual
qmigrate scan examples/legacy_teleportation.py
```

### 2. Ver las diferencias propuestas (`diff`)
Muestra un *diff unificado* con colores sin modificar los archivos en disco:
```bash
qmigrate diff examples/legacy_teleportation.py
```

### 3. Aplicar las migraciones (`apply` o `migrate`)
Reescribe los archivos directamente en el disco (con opción de crear copias `.bak` de seguridad):
```bash
qmigrate apply examples/ --backup
```

### 4. Verificar la ejecución cuántica (`verify`)
Ejecuta el código migrado en el runtime instalado de Qiskit para certificar que compila y simula sin errores:
```bash
qmigrate verify examples/
```

---

## 📋 Tabla de transformaciones soportadas

| API Antigua (Qiskit <1.0) | API Moderna (Qiskit 1.x / 2.x) | Acción de `qmigrate` |
|---|---|---|
| `from qiskit import execute` | `from qiskit import transpile` | `execute(qc, backend, ...)` $\rightarrow$ `backend.run(transpile(qc, backend), ...)` |
| `from qiskit import Aer` | `from qiskit_aer import Aer` | Mueve el import al paquete drop-in `qiskit_aer` |
| `from qiskit import BasicAer` | `from qiskit_aer import Aer` | Mapea simuladores (`qasm_simulator`, `statevector_simulator`) |
| `Aer.get_backend('qasm_simulator')` | `Aer.get_backend('aer_simulator')` | Actualiza a simulador con soporte de circuitos dinámicos y control-flow |
| `from qiskit.tools.visualization import ...` | `from qiskit.visualization import ...` | Mueve funciones de visualización |
| `from qiskit.extensions import ...` | `from qiskit.circuit.library import ...` | Mueve compuertas a la librería estándar de circuitos |
| `from qiskit.tools.jupyter import *` | *(eliminado)* | Elimina la importación y limpia magics como `%qiskit_job_watcher` |
| `qc.cnot(q0, q1)` | `qc.cx(q0, q1)` | Renombra método de compuerta CNOT |
| `qc.toffoli(q0, q1, q2)` | `qc.ccx(q0, q1, q2)` | Renombra compuerta Toffoli |
| `qc.fredkin(q0, q1, q2)` | `qc.cswap(q0, q1, q2)` | Renombra compuerta Fredkin |
| `qc.mct(controls, target)` | `qc.mcx(controls, target)` | Renombra compuerta multi-control X |
| `qc.u1(theta, q)` | `qc.p(theta, q)` | Mapea compuerta de fase U1 a P |
| `qc.u2(phi, lam, q)` | `qc.u(math.pi/2, phi, lam, q)` | Mapea compuerta U2 a U estándar |
| `qc.cu3(theta, phi, lam, c, t)` | `qc.cu(theta, phi, lam, 0, c, t)` | Mapea CU3 a CU estándar |
| `qc.bind_parameters(...)` | `qc.assign_parameters(...)` | Renombra método de asignación de parámetros |
| `qc.qasm()` | `qasm2.dumps(qc)` | Mapea a exportador OpenQASM 2 nativo |
| `gate.c_if(creg, value)` | `with qc.if_test((creg, value)):` | Convierte condición inline al context manager moderno `if_test` |
| `backend.run(assemble(qc, ...))` | `backend.run(qc, ...)` | Desenrosca `assemble()` y transfiere parámetros directamente al backend |

---

## 🧪 Ejecutar la suite de tests

```bash
uv run pytest -v
```

---

## 📖 Uso programático (Python API)

```python
from qmigrate import migrate_source, verify_file

code = '''
from qiskit import QuantumCircuit, execute, Aer
qc = QuantumCircuit(2, 2)
qc.cnot(0, 1)
qc.measure([0, 1], [0, 1])
backend = Aer.get_backend("qasm_simulator")
job = execute(qc, backend, shots=100)
'''

result = migrate_source(code)
print(result.migrated)
# Muestra los cambios realizados y paquetes recomendados
for finding in result.changes:
    print(finding.rule, finding.message)
```
