from fastapi import APIRouter
from fastapi import UploadFile

router = APIRouter(prefix="/api/documents", tags=["documemts"])




@router.post("/upload")
async def upload_document(file:UploadFile):
    content = await file.read()
  
    return {
        "filename": file.filename,
        "content_type":file.content_type,
        "size_bytes": len(content)
        }
    