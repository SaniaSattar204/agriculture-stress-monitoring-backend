from fastapi import APIRouter
router = APIRouter(tags=["health"])


@router.get("/health")
def health():
    return {"status": "ok", "phase": 1, "message": "Backend is running"}
