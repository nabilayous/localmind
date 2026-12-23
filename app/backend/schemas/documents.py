from pydantic import BaseModel
from datetime import datetime


class DocumentMetadata(BaseModel):
    document_id:str
    filename: str
    file_type: str
    file_size: int
    upload_timestamp: datetime
    processing_status: str = "UPLOADED" 
    page_count: int | None = None

class PageText(BaseModel):
    page_number:int | None
    text:str
    is_empty:bool