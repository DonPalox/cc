# QuantaAtlas · Academia Interactiva de Computación Cuántica (ES / EN)

**QuantaAtlas** es una plataforma full-stack bilingüe (**Español / English**) diseñada para enseñar computación cuántica desde cero (nivelación matemática y Python científico) hasta la frontera de investigación e ingeniería 2026 (qLDPC, QSVT, QCVV, Tensor Networks, Shadow Tomography, hardware experimental, NIST PQC, química cuántica y Qiskit 2.x), con simulación real en **Qiskit 2.x + Qiskit Aer + Stim/PyMatching**, evaluación auténtica y un **Radar Cuántico en vivo** de 2 etapas.

---

## Lo que incluye la plataforma

- **14 Tracks / 46 Lecciones universitarias bilingües (ES / EN)**:
  - **Tronco Común (`Pre-0 → 2`)**: Nivelación Matemática & NumPy (`core-pre0`), Intuición y Álgebra Lineal Cuántica (`core-math`), Mecánica Cuántica y Circuito Base (`core-qm`), y Programación Moderna Qiskit 2.x (`core-programming`).
  - **10 Especializaciones**: Algoritmos (`algo`), Hardware (`hw`), QEC/FTQC (`qec`), Software/Mitigación (`sw`), Química/Simulación (`chem`), Criptografía PQC/QKD (`crypto`), QML/QAOA (`qml`), Control/QCVV (`qcvv`), Teoría de Información/Redes Tensoriales (`qit-tn`), e Ingeniería FTQC (`ftqc-eng`).
- **Pedagogía Activa y Evaluación 100% Verificada**:
  - **Diagnóstico Two-Tier al 100%**: las 46 lecciones incluyen ítems de dos niveles (respuesta + justificación conceptual) vinculados a `MISCONCEPTION_CATALOG`.
  - **Misiones de Laboratorio POE 100% autoverificadas**: todas las misiones POE verifican automáticamente el estado vivo en `CircuitStudio`, `BlochSphere3D`, `LinearAlgebraLab`, `SurfaceCodeLab` (Web Worker MWPM + Stim), `BB84Visualizer`, `VariationalLandscapeLab`, `HardwareTable` o `CodeSandbox` (`AST + Qiskit/SciPy/rustworkx/Stim/quanta_hw`).
  - **Escalera PRIMM / Parsons en los 14 tracks**: 32 puzzles estructurados (`Parsons`, `Debug`, `Predict`) cubriendo todas las fases y especializaciones.
  - **Práctica Autocalificada (sin Flashcards en UI)**: **48 ejercicios + 22 Capstones + 14 exámenes sumativos de fase** evaluados en subprocesos Python aislados con comparación difusa de código y registro de logros autónomos.
- **Productividad de Estudio y Diferenciación**:
  - **Buscador Global (`Ctrl+K` / `Cmd+K`)**: paleta modal `<dialog>` sobre lecciones, ecuaciones LaTeX, retos, exámenes, glosario de conceptos erróneos, PRIMM/Parsons y Radar.
  - **Cola de Estudio Diaria ("Hoy en QuantaAtlas")**: plan priorizado automático combinando conceptos erróneos activos, siguiente lección recomendada, PRIMM pendiente, examen de fase listo (>80%) o retos del Grader y alertas del Radar.
  - **Portafolio y Certificado Verificable**: exportación local con huella **SHA-256** (`Web Crypto API`) de tracks completados, exámenes aprobados, misiones POE y logros autónomos, además de hoja de impresión limpia `@media print` (PDF).
  - **Offline-First y PWA**: tipografías variables autoalojadas (`@fontsource-variable/*`, cero peticiones a Google Fonts), manifiesto PWA, Service Worker caché-estrategia (`sw.js`) e instalación progresiva desde Ajustes.
- **Modo Aula B2B y Persistencia Cloud**:
  - Autenticación con aislamiento por perfil (`local` / `profiles`), gestión de cohortes con código de unión, analítica docente por track y estudiante, exportación CSV/JSON segura contra inyección de fórmulas y soporte para SQLite (local) + PostgreSQL/Supabase (`backend/supabase_schema.sql` + migraciones Alembic `0001 -> 0003`).

---

## Arquitectura / Architecture

```
quantum-academy/
├── backend/                  # Python 3.12+ (uv) + FastAPI + Qiskit 2.x + Aer + Stim + PyMatching
│   ├── alembic/              # Migraciones SQLAlchemy Async (0001..0003)
│   ├── app/
│   │   ├── api/              # REST endpoints (auth, instructor, curriculum+search, practice, quantum, progress, radar)
│   │   ├── curriculum/       # 14 tracks, 46 lecciones, exámenes por track, enrichments & content-pack loader
│   │   ├── db/               # SQLAlchemy 2 Async + aiosqlite/asyncpg + repository & pedagogy merge
│   │   ├── practice/         # 48 ejercicios + 22 capstones + grader AST en subproceso aislado
│   │   ├── quantum/          # Aer ideal+ruido, densidad ρ, paisajes VQE/QAOA, QPU profiles & sandbox
│   │   └── radar/            # Radar híbrido 2 etapas (auto-sync >24h, alertas curriculares, AI opcional)
│   ├── supabase_schema.sql   # Esquema PostgreSQL / Supabase con RLS para multi-usuario
│   └── tests/                # Suite pytest completa (calidad psicométrica, auth/B2B, Wave 1-2, simuladores)
├── content/packs/            # Packs declarativos YAML + Markdown + Python (pro-qcvv, pro-qit-shadows-tn, pro-ftqc-engineering)
├── frontend/                 # React 19 + TypeScript + Vite + CodeMirror 6 + KaTeX + Playwright + Vitest
│   ├── public/               # manifest.webmanifest, iconos PNG PWA, sw.js offline
│   └── e2e/                  # Suite Playwright end-to-end multirol
├── scripts/                  # dev.ps1, launch_desktop.py, run_e2e_server.py, sync_radar.py
├── .github/workflows/        # CI (Ruff + Alembic + Pytest + ESLint + Vitest + Build + Playwright) & Radar Sync
├── Dockerfile                # Imagen multi-etapa unificada (SPA Vite + FastAPI)
└── docker-compose.yml        # Despliegue en puerto 8000 con volumen persistente y healthcheck
```

---

## Inicio Rápido / Quickstart

### Opción 1: Script unificado (`scripts/dev.ps1`)
```powershell
cd quantum-academy
powershell -ExecutionPolicy Bypass -File .\scripts\dev.ps1
```
Abre **http://localhost:5173** en tu navegador (backend FastAPI en **http://127.0.0.1:8000**).

### Opción 2: Backend + Frontend manuales
```powershell
# Terminal 1 (Backend)
cd quantum-academy\backend
uv sync
uv run uvicorn app.main:app --reload --port 8000

# Terminal 2 (Frontend)
cd quantum-academy\frontend
npm install
npm run dev -- --port 5173
```

### Despliegue Unificado / Docker Compose
Al compilar `cd frontend && npm run build`, FastAPI sirve automáticamente la SPA compilada y los activos PWA desde `frontend/dist/` en el mismo origen que `/api/*`:
```powershell
cd quantum-academy
docker compose up --build
```

---

## Verificación y Calidad Automatizada

```powershell
# Backend (desde quantum-academy/backend)
uv run ruff check app tests ../scripts/sync_radar.py ../scripts/run_e2e_server.py
uv run alembic heads
uv run pytest -v

# Frontend (desde quantum-academy/frontend)
npm run lint
npm run test
npm run build
npm run test:e2e
```

---

## Actualización del Sector (Radar Híbrido en 2 Etapas) y Atribución

1. **Etapa 1 - Determinista (`$0`, siempre activa)**: consulta la API de **arXiv (`quant-ph`)** (respetando 1 petición cada 3s), **GitHub Releases** (`Qiskit/qiskit`, `quantumlib/Cirq`, `PennyLaneAI/pennylane`, `quantumlib/Stim`) y feeds RSS/Atom oficiales, mapeando alertas a cada track y módulo.
   ```powershell
   cd quantum-academy\backend
   uv run python ..\scripts\sync_radar.py --export-json ..\backend\data\radar-snapshot.json
   ```
2. **Etapa 2 - Síntesis IA opcional**: configura `GEMINI_API_KEY` u `OPENAI_API_KEY` en **Configuración** (solo instructores en modo `profiles`) o `backend/.env` para sintetizar y traducir micro-lecciones interactivas. Sin clave funciona íntegramente en modo determinista local.
3. **Atribución arXiv**: los metadatos y resúmenes científicos obtenidos desde **arXiv.org** están sujetos a los términos de uso de la API de arXiv ([https://info.arxiv.org/help/api/index.html](https://info.arxiv.org/help/api/index.html)) y a la licencia de cada artículo.
