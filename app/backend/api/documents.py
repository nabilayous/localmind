from fastapi import APIRouter
from fastapi import UploadFile,HTTPException
from app.backend.services.validation import validate_upload, UploadValidationError

router = APIRouter(prefix="/api/documents", tags=["documemts"])




@router.post("/upload")
async def upload_document(file:UploadFile):
    content = await file.read()
    try:
        file_type = validate_upload(file.filename, content)
    except UploadValidationError as error:
        raise HTTPException(400,detail=str(error))
  
    return {
        "filename": file.filename,
        "content_type":file.content_type,
        "size_bytes": len(content),
        "file_type": file_type

        }
    