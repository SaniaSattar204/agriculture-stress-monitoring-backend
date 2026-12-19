from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict


class CsvUploadRead(BaseModel):
    id: UUID
    field_id: UUID | None
    file_name: str
    total_rows: int
    valid_rows: int
    invalid_rows: int
    upload_status: str
    validation_report: dict | None
    uploaded_at: datetime | None = None
    model_config = ConfigDict(from_attributes=True)
