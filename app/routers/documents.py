from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, Query, Request
import sqlite3

from app import crud
from app.config import UPLOAD_DIR
from app.database import get_db
from app.schemas.documents import (
    DocumentChunkResponse,
    DocumentSummary,
    UploadDocumentResponse,
)
from app.services.embeddings import embed_text, serialize_embedding
from app.services.file_parser import SUPPORTED_SUFFIXES, parse_document_text
from app.services.text_splitter import split_text


router = APIRouter(prefix="/documents", tags=["documents"])


def _safe_upload_path(filename: str) -> Path:
    original_name = Path(filename).name
    suffix = Path(original_name).suffix.lower()
    if suffix not in SUPPORTED_SUFFIXES:
        supported = ", ".join(sorted(SUPPORTED_SUFFIXES))
        raise HTTPException(status_code=400, detail=f"暂不支持该文件格式，仅支持：{supported}")

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    return UPLOAD_DIR / f"{uuid4().hex}{suffix}"


@router.post("/upload", response_model=UploadDocumentResponse)
async def upload_document(
    request: Request,
    filename: str = Query(..., description="原始文件名，例如 sample.txt"),
    db: sqlite3.Connection = Depends(get_db),
):
    upload_path = _safe_upload_path(filename)

    try:
        with upload_path.open("wb") as buffer:
            async for chunk in request.stream():
                buffer.write(chunk)

        text = parse_document_text(upload_path)
        raw_chunks = split_text(text)
        chunks = [
            {
                "chunk_index": index,
                "content": content,
                "embedding": serialize_embedding(embed_text(content)),
            }
            for index, content in enumerate(raw_chunks)
        ]

        document = crud.create_document_with_chunks(
            db,
            filename=Path(filename).name,
            suffix=upload_path.suffix,
            file_size=upload_path.stat().st_size,
            text=text,
            stored_path=str(upload_path),
            chunks=chunks,
        )
        return {"document": document, "chunk_count": len(chunks)}

    except ValueError as exc:
        upload_path.unlink(missing_ok=True)
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("", response_model=list[DocumentSummary])
def list_documents(db: sqlite3.Connection = Depends(get_db)):
    return crud.list_documents(db)


@router.get("/{document_id}", response_model=DocumentSummary)
def get_document(document_id: int, db: sqlite3.Connection = Depends(get_db)):
    document = crud.get_document(db, document_id)
    if document is None:
        raise HTTPException(status_code=404, detail="文档不存在")
    return document


@router.get("/{document_id}/chunks", response_model=list[DocumentChunkResponse])
def list_document_chunks(document_id: int, db: sqlite3.Connection = Depends(get_db)):
    if crud.get_document(db, document_id) is None:
        raise HTTPException(status_code=404, detail="文档不存在")
    return crud.list_chunks(db, document_id)
