# QuantaAtlas — Academia Interactiva de Computación Cuántica (ES / EN)

**QuantaAtlas** es una plataforma full-stack bilingüe (**Español / English**) para aprender computación cuántica desde cero (álgebra lineal y teoría de la complejidad) hasta la frontera actual del sector (QEC/qLDPC, QSVT, hardware experimental, NIST PQC, simulación química, software híbrido HPC-Quantum y QML), con simulación real en **Qiskit 2.x + Qiskit Aer** y un **Radar Cuántico en vivo** de 2 etapas.

---

## Arquitectura / Architecture

```
quantum-academy/
├── backend/                # Python 3.13+ (uv) + FastAPI + Qiskit 2.6 + Aer + SQLite
│   ├── app/
│   │   ├── api/            # Endpoints REST (curriculum, practice, quantum, progress, radar)
│   │   ├── curriculum/     # Tronco común (Fases 0-2, profundos) + 7 especializaciones (28 lecciones)
│   │   ├── db/             # SQLAlchemy 2 Async + aiosqlite + Export/Import JSON v2
│   │   ├── practice/       # 12 ejercicios autocalificados + 7 Capstones + 32 flashcards SM-2
│   │   ├── quantum/        # Aer ideal+ruido, matriz de densidad ρ, paisajes VQE/QAOA, AST sandbox
│   │   └── radar/          # Radar híbrido 2 etapas (auto-sync >24h, alertas curriculares, AI config)
│   ├── supabase_schema.sql # Esquema PostgreSQL / Supabase con RLS optimizado para multi-usuario
│   └── tests/              # Suite pytest completa
├── frontend/               # React 19 + TS + Vite (code-splitting React.lazy, deep links, SVG/3D labs)
├── scripts/                # Lanzador dev.ps1 (Windows) y sync_radar.py (CLI / cron)
├── Dockerfile              # Imagen multi-etapa unificada (SPA Vite + FastAPI + Qiskit Aer)
└── docker-compose.yml      # Despliegue local/servidor en puerto 8000 con volumen persistente
```

---

## Inicio Rápido / Quickstart (Windows)

### Opción 1: Script unificado (`scripts/dev.ps1`)
```powershell
cd quantum-academy
powershell -ExecutionPolicy Bypass -File .\scripts\dev.ps1
```
Luego abre **http://localhost:5173** en tu navegador (backend FastAPI en **http://127.0.0.1:8000**).

### Opción 2: Paso a paso manual

#### 1. Backend
```powershell
cd quantum-academy\backend
uv sync
uv run uvicorn app.main:app --reload --port 8000
```

#### 2. Frontend
```powershell
cd quantum-academy\frontend
npm install
npm run dev -- --port 5173
```

---

## Actualización Constante del Sector (Radar Híbrido en 2 Etapas)

1. **Etapa 1 — Determinista (\$0, siempre activa):**
   - Consulta en vivo la API de **arXiv (`quant-ph`)** respetando la política de 1 petición cada 3 segundos, **GitHub Releases** (`Qiskit/qiskit`, `quantumlib/Cirq`, `PennyLaneAI/pennylane`, `quantumlib/Stim`) y feeds RSS/Atom oficiales.
   - Clasifica cada novedad por especialización y módulo afectado, calcula puntaje de impacto y genera un resumen contextual bilingüe.
   - Puedes sincronizar desde el botón **Sincronizar ahora** en la UI o ejecutando:
     ```powershell
     cd quantum-academy\backend
     uv run python ..\scripts\sync_radar.py
     ```
2. **Etapa 2 — Síntesis IA opcional bajo demanda:**
   - Configura y prueba `GEMINI_API_KEY` u `OPENAI_API_KEY` directamente desde **Configuración / Settings** (se persisten en `backend/.env` sin exponer secretos) o editando `.env` manualmente.
   - Habilita síntesis generativa de micro-lecciones bilingües con ecuaciones LaTeX y mini-quiz interactivo evaluable desde Radar o dentro de cada lección.
   - Sin API key, toda la plataforma sigue funcionando al 100% en modo determinista local (`$0`), incluyendo auto-sincronización silenciosa al iniciar cuando han transcurrido >24h desde el último sync.

---

## Rutas URL y Modo Unificado / Deep Links & Docker Production

- **Navegación por URL real (History API):** soporta recarga (`F5`) y botones Atrás/Adelante para `/`, `/lessons/<id>`, `/practice/<tab>/<id>`, `/labs/<lab>`, `/hardware` y `/radar`.
- **Servidor unificado:** al compilar `cd frontend; npm run build`, FastAPI (`uvicorn app.main:app --port 8000`) sirve automáticamente la SPA optimizada con *code splitting* junto con `/api/*` en el mismo origen.
- **Docker Compose:**
  ```powershell
  cd quantum-academy
  docker compose up --build
  ```
- **Multi-usuario en la nube (Supabase / PostgreSQL):** ejecuta [backend/supabase_schema.sql](backend/supabase_schema.sql) para crear las tablas con índices B-Tree y políticas Row Level Security (`(select auth.uid()) = user_id`), y configura `DATABASE_URL` en `backend/.env`.

---

## Atribución de Datos y Licencias / Data Attribution

- Los metadatos y resúmenes científicos obtenidos en vivo desde **arXiv.org** están sujetos a los términos de uso de la API de arXiv ([https://info.arxiv.org/help/api/index.html](https://info.arxiv.org/help/api/index.html)) y a la licencia individual de cada artículo. Gracias a arXiv por el acceso abierto a sus preprints.
