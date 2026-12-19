from pathlib import Path
from uuid import uuid4
from fastapi import UploadFile, HTTPException
from app.core.config import settings


async def save_upload(upload: UploadFile, allowed_extensions: set[str], subfolder: str) -> tuple[str, int]:
    original_name = Path(upload.filename or "upload").name
    suffix = Path(original_name).suffix.lower()
    if suffix not in allowed_extensions:
        raise HTTPException(status_code=415, detail=f"Unsupported file extension: {suffix or 'none'}")

    content = await upload.read(settings.max_upload_bytes + 1)
    if not content:
        raise HTTPException(status_code=400, detail="Uploaded file is empty")
    if len(content) > settings.max_upload_bytes:
        raise HTTPException(status_code=413, detail="File exceeds configured upload size limit")

    root = settings.local_storage_dir / subfolder
    root.mkdir(parents=True, exist_ok=True)
    stored_name = f"{uuid4().hex}{suffix}"
    destination = root / stored_name
    destination.write_bytes(content)
    relative_path = str(Path(subfolder) / stored_name).replace("\\", "/")
    return relative_path, len(content)
