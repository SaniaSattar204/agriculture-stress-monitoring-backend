from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field as PydanticField


class FieldCreate(BaseModel):
    field_name: str = PydanticField(min_length=1, max_length=150)
    crop_type: str = PydanticField(default="wheat", max_length=50)
    latitude: float = PydanticField(ge=-90, le=90)
    longitude: float = PydanticField(ge=-180, le=180)
    area_hectares: float | None = PydanticField(default=None, gt=0)


class FieldRead(FieldCreate):
    id: UUID
    created_at: datetime | None = None
    model_config = ConfigDict(from_attributes=True)
