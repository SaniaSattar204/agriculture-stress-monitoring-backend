from fastapi import APIRouter
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi import Depends
from app.db.session import get_db
from app.db.models import ModelVersion

router = APIRouter(prefix="/api/v1/models", tags=["models"])


@router.get("")
def list_models(db: Session = Depends(get_db)):
    items = db.scalars(select(ModelVersion).order_by(ModelVersion.created_at.desc())).all()
    return {"phase": 1, "models": [
        {"id": str(x.id), "model_name": x.model_name, "task_name": x.task_name,
         "version": x.version, "status": x.status} for x in items
    ]}
