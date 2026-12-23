from pathlib import Path
import uuid
from app.backend.schemas.documents import DocumentMetadata



DATA_DIR = Path("data")
UPLOAD_DIR = DATA_DIR / "uploads"
METADATA_DIR = DATA_DIR / "metadata"

def generate_document_id():

    uuid_32 =  uuid.uuid4().hex
    uuid_12 =  uuid_32[:12]
    return "doc_" + uuid_12

def save_upload(document_id:str, file_type:str, content:bytes):
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    path = UPLOAD_DIR / f"{document_id}.{file_type}"
    path.write_bytes(content)
    return path


def save_metadata(metadata: DocumentMetadata):
    METADATA_DIR.mkdir(parents=True, exist_ok=True)
    path = METADATA_DIR / f"{metadata.document_id}.json"
    path.write_text(metadata.model_dump_json(indent=2))
    return path
