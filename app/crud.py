from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models import Document, DocumentChunk


def create_document_with_chunks(
    db: Session,
    *,
    filename: str,
    suffix: str,
    file_size: int,
    text: str,
    stored_path: str,
    chunks: list[dict],
) -> Document:
    document = Document(
        filename=filename,
        suffix=suffix,
        file_size=file_size,
        text_length=len(text),
        preview=text[:200],
        stored_path=stored_path,
    )
    db.add(document)
    db.flush()

    for chunk in chunks:
        db.add(
            DocumentChunk(
                document_id=document.id,
                chunk_index=chunk["chunk_index"],
                content=chunk["content"],
                embedding=chunk["embedding"],
            )
        )

    db.commit()
    db.refresh(document)
    return document


def list_documents(db: Session) -> list[Document]:
    statement = select(Document).order_by(Document.created_at.desc(), Document.id.desc())
    return list(db.scalars(statement))


def get_document(db: Session, document_id: int) -> Document | None:
    return db.get(Document, document_id)


def list_chunks(db: Session, document_id: int) -> list[DocumentChunk]:
    statement = (
        select(DocumentChunk)
        .where(DocumentChunk.document_id == document_id)
        .order_by(DocumentChunk.chunk_index)
    )
    return list(db.scalars(statement))


def list_all_chunks(db: Session) -> list[DocumentChunk]:
    statement = (
        select(DocumentChunk)
        .options(selectinload(DocumentChunk.document))
        .order_by(DocumentChunk.document_id, DocumentChunk.chunk_index)
    )
    return list(db.scalars(statement))
