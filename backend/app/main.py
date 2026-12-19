from fastapi import FastAPI
from app.core.config import settings
from app.api.routes import health, fields, assets, csv_uploads, models, predictions
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title=settings.app_name,
    description="Phase 1 API foundation for wheat water-stress monitoring. No real AI predictions are made in Phase 1.",
    version="0.1.0",
)

app.include_router(health.router)
app.include_router(fields.router)
app.include_router(assets.router)
app.include_router(csv_uploads.router)
app.include_router(models.router)
app.include_router(predictions.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Agriculture Stress Monitoring API", "docs": "/docs", "phase": 1}
