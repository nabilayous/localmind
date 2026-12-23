from fastapi import APIRouter


router = APIRouter(prefix="/api", tags=["health"])




@router.get("/health")
def health():
    return "<h1>My Nanila</h1>"
