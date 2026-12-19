from uuid import UUID
from fastapi import APIRouter, Depends, File, Form, UploadFile, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models import Field, CsvUpload, Observation
from app.core.config import settings
from app.services.storage import save_upload
from app.services.csv_validation import validate_csv_bytes
from app.schemas.csv_upload import CsvUploadRead

router = APIRouter(prefix="/api/v1/csv-uploads", tags=["csv uploads"])


@router.post("", response_model=CsvUploadRead, status_code=201)
async def upload_csv(
    file: UploadFile = File(...),
    field_id: UUID | None = Form(default=None),
    db: Session = Depends(get_db),
):
    if field_id and not db.get(Field, field_id):
        raise HTTPException(status_code=404, detail="Field not found")
    filename = (file.filename or "upload.csv").replace("\\", "/").split("/")[-1]
    suffix = __import__("pathlib").Path(filename).suffix.lower()
    if suffix not in settings.csv_extensions:
        raise HTTPException(status_code=415, detail="Only .csv files are accepted")
    content = await file.read(settings.max_upload_bytes + 1)
    if not content:
        raise HTTPException(status_code=400, detail="Uploaded CSV is empty")
    if len(content) > settings.max_upload_bytes:
        raise HTTPException(status_code=413, detail="File exceeds configured upload size limit")

    report = validate_csv_bytes(content)
    path, _ = await save_upload(
        UploadFile(filename=filename, file=__import__("io").BytesIO(content)),
        settings.csv_extensions, "csv"
    )
    upload_record = CsvUpload(
        field_id=field_id, file_name=filename, storage_path=path,
        total_rows=report["total_rows"], valid_rows=report["valid_rows"],
        invalid_rows=report["invalid_rows"],
        upload_status="completed" if report["invalid_rows"] == 0 and not report["errors"] else "completed_with_errors",
        validation_report={"errors": report["errors"]},
    )
    db.add(upload_record)
    db.flush()

    # Parsed observations are stored only when a field has been selected/associated.
    if field_id:
        for row in report["valid_records"]:
            db.add(Observation(field_id=field_id, csv_upload_id=upload_record.id, **row))
    db.commit()
    db.refresh(upload_record)
    return upload_record


@router.get("/{upload_id}", response_model=CsvUploadRead)
def get_csv_upload(upload_id: UUID, db: Session = Depends(get_db)):
    item = db.get(CsvUpload, upload_id)
    if not item:
        raise HTTPException(status_code=404, detail="CSV upload not found")
    return item
