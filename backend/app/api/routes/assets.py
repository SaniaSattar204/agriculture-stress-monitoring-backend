from uuid import UUID
from fastapi import APIRouter, Depends, File, Form, UploadFile, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models import Field, UploadedAsset
from app.core.config import settings
from app.services.storage import save_upload
from app.schemas.asset import AssetRead

router = APIRouter(prefix="/api/v1/assets", tags=["assets"])


@router.post("", response_model=AssetRead, status_code=201)
async def upload_asset(
    file: UploadFile = File(...),
    field_id: UUID | None = Form(default=None),
    image_type: str = Form(default="unknown"),
    source: str | None = Form(default=None),
    licence: str | None = Form(default=None),
    db: Session = Depends(get_db),
):
    if field_id and not db.get(Field, field_id):
        raise HTTPException(status_code=404, detail="Field not found")
    path, size = await save_upload(file, settings.image_extensions, "assets")
    item = UploadedAsset(
        field_id=field_id, file_name=(file.filename or "upload").replace("\\", "/").split("/")[-1],
        storage_path=path, file_type=file.content_type or "application/octet-stream",
        image_type=image_type, file_size_bytes=size, source=source, licence=licence,
        processing_status="stored",
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.get("/{asset_id}", response_model=AssetRead)
def get_asset(asset_id: UUID, db: Session = Depends(get_db)):
    item = db.get(UploadedAsset, asset_id)
    if not item:
        raise HTTPException(status_code=404, detail="Asset not found")
    return item
