from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.db.session import get_db
from app.db.models import Field
from app.schemas.field import FieldCreate, FieldRead

router = APIRouter(prefix="/api/v1/fields", tags=["fields"])


@router.post("", response_model=FieldRead, status_code=201)
def create_field(payload: FieldCreate, db: Session = Depends(get_db)):
    item = Field(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.get("", response_model=list[FieldRead])
def list_fields(db: Session = Depends(get_db)):
    return list(db.scalars(select(Field).order_by(Field.created_at.desc())).all())


@router.get("/{field_id}", response_model=FieldRead)
def get_field(field_id: UUID, db: Session = Depends(get_db)):
    item = db.get(Field, field_id)
    if not item:
        raise HTTPException(status_code=404, detail="Field not found")
    return item
