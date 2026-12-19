import uuid
from datetime import date, datetime
from sqlalchemy import (
    BigInteger, Date, DateTime, Float, ForeignKey, Integer, Numeric,
    String, Text, func, JSON
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Uuid
from app.db.session import Base

JSON_TYPE = JSON().with_variant(JSONB, "postgresql")


class Field(Base):
    __tablename__ = "fields"
    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    field_name: Mapped[str] = mapped_column(String(150), nullable=False, index=True)
    crop_type: Mapped[str] = mapped_column(String(50), nullable=False, default="wheat")
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)
    area_hectares: Mapped[float | None] = mapped_column(Numeric(10, 2), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class UploadedAsset(Base):
    __tablename__ = "uploaded_assets"
    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    field_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("fields.id"), nullable=True, index=True)
    file_name: Mapped[str] = mapped_column(String(255), nullable=False)
    storage_path: Mapped[str] = mapped_column(Text, nullable=False)
    file_type: Mapped[str] = mapped_column(String(50), nullable=False)
    image_type: Mapped[str] = mapped_column(String(40), nullable=False, default="unknown")
    file_size_bytes: Mapped[int] = mapped_column(BigInteger, nullable=False)
    source: Mapped[str | None] = mapped_column(String(150), nullable=True)
    licence: Mapped[str | None] = mapped_column(String(255), nullable=True)
    captured_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    upload_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    processing_status: Mapped[str] = mapped_column(String(30), nullable=False, default="stored")


class CsvUpload(Base):
    __tablename__ = "csv_uploads"
    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    field_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("fields.id"), nullable=True, index=True)
    file_name: Mapped[str] = mapped_column(String(255), nullable=False)
    storage_path: Mapped[str | None] = mapped_column(Text, nullable=True)
    total_rows: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    valid_rows: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    invalid_rows: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    upload_status: Mapped[str] = mapped_column(String(30), nullable=False, default="validated")
    validation_report: Mapped[dict | None] = mapped_column(JSON_TYPE, nullable=True)
    uploaded_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class Observation(Base):
    __tablename__ = "observations"
    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    field_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("fields.id"), nullable=False, index=True)
    csv_upload_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("csv_uploads.id"), nullable=True, index=True)
    observation_date: Mapped[date] = mapped_column(Date, nullable=False)
    soil_moisture: Mapped[float | None] = mapped_column(Numeric(8, 2), nullable=True)
    temperature_c: Mapped[float | None] = mapped_column(Numeric(8, 2), nullable=True)
    rainfall_mm: Mapped[float | None] = mapped_column(Numeric(8, 2), nullable=True)
    humidity_pct: Mapped[float | None] = mapped_column(Numeric(8, 2), nullable=True)
    ndvi: Mapped[float | None] = mapped_column(Numeric(8, 4), nullable=True)
    ndmi: Mapped[float | None] = mapped_column(Numeric(8, 4), nullable=True)
    stress_label: Mapped[str | None] = mapped_column(String(80), nullable=True)
    source_dataset: Mapped[str | None] = mapped_column(String(150), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class ModelVersion(Base):
    __tablename__ = "model_versions"
    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    model_name: Mapped[str] = mapped_column(String(150), nullable=False)
    task_name: Mapped[str] = mapped_column(String(100), nullable=False)
    model_type: Mapped[str] = mapped_column(String(60), nullable=False)
    framework: Mapped[str] = mapped_column(String(60), nullable=False)
    version: Mapped[str] = mapped_column(String(50), nullable=False)
    input_type: Mapped[str] = mapped_column(String(40), nullable=False)
    model_path: Mapped[str] = mapped_column(Text, nullable=False)
    preprocessing_config: Mapped[dict] = mapped_column(JSON_TYPE, nullable=False, default=dict)
    class_labels: Mapped[dict | None] = mapped_column(JSON_TYPE, nullable=True)
    evaluation_metrics: Mapped[dict | None] = mapped_column(JSON_TYPE, nullable=True)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="inactive")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class Prediction(Base):
    __tablename__ = "predictions"
    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    field_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("fields.id"), nullable=True)
    asset_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("uploaded_assets.id"), nullable=True)
    observation_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("observations.id"), nullable=True)
    csv_upload_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("csv_uploads.id"), nullable=True)
    model_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("model_versions.id"), nullable=False)
    input_type: Mapped[str] = mapped_column(String(40), nullable=False)
    predicted_class: Mapped[str | None] = mapped_column(String(100), nullable=True)
    confidence_score: Mapped[float | None] = mapped_column(Numeric(8, 5), nullable=True)
    anomaly_score: Mapped[float | None] = mapped_column(Numeric(8, 5), nullable=True)
    prediction_result: Mapped[dict] = mapped_column(JSON_TYPE, nullable=False, default=dict)
    warnings: Mapped[dict | None] = mapped_column(JSON_TYPE, nullable=True)
    prediction_status: Mapped[str] = mapped_column(String(30), nullable=False, default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
