## Backend (`backend/`)

**Stack:** Python 3.13, FastAPI, Uvicorn, pyodbc, uv (lock: `uv.lock`)

**Commands** (run from `backend/`):
```bash
uv run uvicorn main:app --reload   # dev server (localhost:8000)
uv run python main.py              # same via __main__ entrypoint
uv run python -c "from main import app; print([r.path for r in app.routes])"
uv add <package>                   # add dependency
uv sync                            # sync environment
```

**Architecture:**
```
HTTP → apis/ → services/ → repository/ → SQL Server
```
- `main.py` — app factory, router registration
- `apis/` — Pydantic validation only, calls services
- `services/` — business logic, connection management. Never imports from `apis/`.
- `repository/` — raw SQL (no ORM), each function accepts `pyodbc.Connection`

**Config:** `backend/.env` with `DATABASE_URL`. Loaded via `pydantic-settings` in `config.py`. Connection via `database.get_connection()` context manager.

**DB:** SQL Server via `pyodbc`. Table `Persona` (`docIdentidad` PK, `nombre`, `apellido`, `edad`, `email`). También es posible conectar con Firebase y conectarse a Firestore

**Hot-reload:** both `uv run uvicorn main:app --reload` and `uv run python main.py` enable reload.