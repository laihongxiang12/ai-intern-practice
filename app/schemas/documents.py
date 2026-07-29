from datetime import datetime

from pydantic import BaseModel


class DocumentSummary(BaseModel):
    id: int
    filename: str
    suffix: str
    file_size: int
    text_length: int
    preview: str
    created_at: datetime

    model_config = {"from_attributes": True}


class DocumentChunkResponse(BaseModel):
    id: int
    document_id: int
    chunk_index: int
    content: str

    model_config = {"from_attributes": True}


class UploadDocumentResponse(BaseModel):
    document: DocumentSummary
    chunk_count: int

