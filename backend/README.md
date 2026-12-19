# Agriculture Stress Monitoring & Anomaly Detection

## Project Overview

Agriculture Stress Monitoring & Anomaly Detection is an AI-based project designed to monitor agricultural conditions and identify crop stress using environmental and remote-sensing data.

**Phase 1 focuses on wheat water-stress monitoring and backend API development.**

## Backend Technologies

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pydantic
- Pytest

## Implemented Features (Phase 1)

- REST API development using FastAPI.
- PostgreSQL database integration.
- Database models and migrations.
- Field creation and retrieval.
- Image and asset upload with local storage.
- CSV upload and data validation.
- Observation data storage.
- Model registry API.
- Prediction endpoint reserved for future AI model integration.
- Automated API testing.

## API Endpoints

| Method | Endpoint                          | Description                            |
| ------ | --------------------------------- | -------------------------------------- |
| GET    | `/health`                         | Check API health                       |
| GET    | `/api/v1/fields`                  | List fields                            |
| POST   | `/api/v1/fields`                  | Create a field                         |
| GET    | `/api/v1/fields/{field_id}`       | Get field details                      |
| POST   | `/api/v1/assets`                  | Upload an asset                        |
| GET    | `/api/v1/assets/{asset_id}`       | Get asset details                      |
| POST   | `/api/v1/csv-uploads`             | Upload and validate CSV                |
| GET    | `/api/v1/csv-uploads/{upload_id}` | Get CSV upload details                 |
| GET    | `/api/v1/models`                  | List registered models                 |
| POST   | `/api/v1/predictions`             | Reserved for AI prediction integration |

## Project Setup

### 1. Clone Repository

```bash
git clone https://github.com/SaniaSattar204/agriculture-stress-monitoring-backend.git
cd agriculture-stress-monitoring-backend/backend
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

Create a `.env` file using `.env.example` and configure the database connection and other required settings.

### 5. Run Database Migrations

```bash
alembic upgrade head
```

### 6. Start the Backend

```bash
uvicorn app.main:app --reload
```

### 7. Open API Documentation

Visit:

`http://127.0.0.1:8000/docs`

## Testing

Run automated tests:

```bash
pytest -v
```

**Phase 1 test results:** 6 tests passed.

## Current Project Status

Phase 1 backend foundation has been implemented and tested.

Real AI predictions are not enabled in Phase 1. The prediction endpoint is reserved for integration with the trained AI model in a later phase.

## Repository

[GitHub Repository](https://github.com/SaniaSattar204/agriculture-stress-monitoring-backend)
