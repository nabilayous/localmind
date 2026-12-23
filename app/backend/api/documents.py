from fastapi import APIRouter
from fastapi import UploadFile,HTTPException
from app.backend.services.validation import validate_upload, UploadValidationError ,MAX_FILE_SIZE
from app.backend.services.storage import *
from app.backend.schemas.documents import *
from datetime import datetime, timezone

router = APIRouter(prefix="/api/documents", tags=["documemts"])





@router.post("/upload",response_model=DocumentMetadata)
async def upload_document(file:UploadFile):
    content = await file.read(size= MAX_FILE_SIZE + 1)
    try:
        file_type = validate_upload(file.filename, content)
        document_id = generate_document_id()
        save_upload(document_id,file_type,content)
        metadata = DocumentMetadata(
            document_id=document_id,
            filename=file.filename,
            file_type=file_type,
            file_size=len(content),
            upload_timestamp=datetime.now(timezone.utc),
        )
        save_metadata(metadata)
    except UploadValidationError as error:
        raise HTTPException(400,detail=str(error))
  
    return metadata
    