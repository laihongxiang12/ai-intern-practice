from dataclasses import dataclass


@dataclass
class Document:
    id: int
    filename: str
    suffix: str
    file_size: int
    text_length: int
    preview: str
    stored_path: str
    created_at: str


@dataclass
class DocumentChunk:
    id: int
    document_id: int
    chunk_index: int
    content: str
    embedding: str
    created_at: str
    document: Document | None = None

