# Agriculture Stress Monitoring & Anomaly Detection — Backend (Phase 1)

This is the Phase 1 backend foundation for **wheat water-stress monitoring**.

## Phase 1 boundary

- Accept and validate field information.
- Accept image/raster assets and store the files locally; PostgreSQL stores metadata and storage paths.
- Accept CSV observations, validate rows, and save valid observations when a `field_id` is supplied.
- Create the six database tables specified in the project guide.
- Keep `model_versions` and `predictions` empty/inactive initially.
- `POST /api/v1/predictions` returns HTTP 501. **No real AI prediction is made in Phase 1.**

Real model integration is Phase 2, after the AI team provides a tested artifact, preprocessing rules, feature/band schema, dependencies and test samples.

## Technology

Python, FastAPI, Pydantic, SQLAlchemy, PostgreSQL, local file storage, pytest, Swagger UI.

## Requirements

- Python 3.10 or newer (Python 3.11/3.12 is recommended for a student project).
- PostgreSQL installed and running.
- VS Code and Git.

## Windows PowerShell setup

Run these commands from the project folder:

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

If PowerShell blocks activation for this terminal only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## PostgreSQL database

Create a database named `wheat_stress` in PostgreSQL (for example, using pgAdmin).

Edit `.env` and set your actual local PostgreSQL username/password:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/wheat_stress
```

Do not share your password and do not commit `.env` to GitHub.

## Create the six tables

For this starter version, create tables with:

```powershell
python -c "from app.db.session import Base, engine; from app.db import models; Base.metadata.create_all(bind=engine); print('Six tables created')"
```

Alembic is included as a dependency and an `alembic/` folder is reserved. Add and apply versioned migrations before team deployment or production handoff. The above command is a local bootstrap shortcut, not a replacement for migrations.

## Run the API

```powershell
uvicorn app.main:app --reload
```

Open:
- API documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

## Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check service |
| POST | `/api/v1/fields` | Create field |
| GET | `/api/v1/fields` | List fields |
| GET | `/api/v1/fields/{field_id}` | Get one field |
| POST | `/api/v1/assets` | Upload image/raster file |
| GET | `/api/v1/assets/{asset_id}` | Get asset metadata |
| POST | `/api/v1/csv-uploads` | Upload and validate CSV |
| GET | `/api/v1/csv-uploads/{upload_id}` | Get CSV upload summary |
| GET | `/api/v1/models` | List registered models (empty initially) |
| POST | `/api/v1/predictions` | Disabled in Phase 1; returns 501 |

## CSV format

The required date column must be ISO format `YYYY-MM-DD`. Supported column names include:
`Date` / `observation_date`, `SM%` / `soil_moisture`, `AirT` / `temperature_c`,
`RH%` / `humidity_pct`, `NDVI`, `NDMI`, `Stress` / `stress_label`.

Only `observation_date` is mandatory. Other measurement columns are optional and remain NULL if absent. Humidity must be 0–100, NDVI/NDMI must be -1 to 1, and soil moisture/rainfall cannot be negative.

If `field_id` is supplied with the CSV upload, valid rows are inserted into `observations`. Without a field ID, the CSV is validated and its batch metadata is stored, but parsed observations are not assigned to a field.

The sample dataset in the project conversation is explicitly synthetic/demo data. Do not present its labels as scientific ground truth.

## Test

```powershell
pytest -q
```

Tests use an isolated in-memory SQLite database so they do not require PostgreSQL. The application itself is configured for PostgreSQL by default.

## Storage

Uploaded files are stored under `storage/assets/` and `storage/csv/`. The database stores relative storage paths, not binary file contents. The local storage implementation is for development. A shared team deployment should use an approved object-storage bucket (e.g. Supabase Storage) and keep credentials in environment variables.

## Important handoff items

Before connecting the frontend, agree with the frontend member on:
- API base URL.
- Field creation request and response shape.
- Multipart field names (`file`, `field_id`, `image_type`, `source`, `licence`).
- CSV accepted headers and date format.
- Error response handling (400/404/413/415/422/501).

Before Phase 2, obtain the trained model artifact, preprocessing implementation/configuration, exact feature or spectral-band order, units, resolution, nodata handling, class labels, dependency versions, model version and test samples from the AI team.
