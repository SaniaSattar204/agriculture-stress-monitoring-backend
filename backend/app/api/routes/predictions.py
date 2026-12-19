from fastapi import APIRouter, HTTPException, status

router = APIRouter(prefix="/api/v1/predictions", tags=["predictions"])


@router.post("", status_code=status.HTTP_501_NOT_IMPLEMENTED)
def predictions_not_enabled():
    raise HTTPException(
        status_code=501,
        detail="Real predictions are disabled in Phase 1. Enable this endpoint only after the AI team supplies a tested model artifact and preprocessing specification."
    )
