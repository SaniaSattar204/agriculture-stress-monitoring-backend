from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict


class AssetRead(BaseModel):
    id: UUID
    field_id: UUID | None
    file_name: str
    storage_path: str
    file_type: str
    image_type: str
    file_size_bytes: int
    source: str | None
    licence: str | None
    processing_status: str
    upload_date: datetime | None = None
    model_config = ConfigDict(from_attributes=True)
