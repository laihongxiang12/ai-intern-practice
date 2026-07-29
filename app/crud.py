import sqlite3

from app.models import Document, DocumentChunk


def _row_to_document(row: sqlite3.Row) -> Document:
    return Document(
        id=row["id"],
        filename=row["filename"],
        suffix=row["suffix"],
        file_size=row["file_size"],
        text_length=row["text_length"],
        preview=row["preview"],
        stored_path=row["stored_path"],
        created_at=row["created_at"],
    )


def _row_to_chunk(row: sqlite3.Row) -> DocumentChunk:
    return DocumentChunk(
        id=row["id"],
        document_id=row["document_id"],
        chunk_index=row["chunk_index"],
        content=row["content"],
        embedding=row["embedding"],
        created_at=row["created_at"],
    )


def create_document_with_chunks(
    db: sqlite3.Connection,
    *,
    filename: str,
    suffix: str,
    file_size: int,
    text: str,
    stored_path: str,
    chunks: list[dict],
) -> Document:
    cursor = db.execute(
        """
        INSERT INTO documents (filename, suffix, file_size, text_length, preview, stored_path)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (filename, suffix, file_size, len(text), text[:200], stored_path),
    )
    document_id = cursor.lastrowid

    db.executemany(
        """
        INSERT INTO document_chunks (document_id, chunk_index, content, embedding)
        VALUES (?, ?, ?, ?)
        """,
        [
            (
                document_id,
                chunk["chunk_index"],
                chunk["content"],
                chunk["embedding"],
            )
            for chunk in chunks
        ],
    )
    db.commit()

    document = get_document(db, int(document_id))
    if document is None:
        raise RuntimeError("文档入库后读取失败")
    return document


def list_documents(db: sqlite3.Connection) -> list[Document]:
    rows = db.execute(
        "SELECT * FROM documents ORDER BY created_at DESC, id DESC"
    ).fetchall()
    return [_row_to_document(row) for row in rows]


def get_document(db: sqlite3.Connection, document_id: int) -> Document | None:
    row = db.execute("SELECT * FROM documents WHERE id = ?", (document_id,)).fetchone()
    if row is None:
        return None
    return _row_to_document(row)


def list_chunks(db: sqlite3.Connection, document_id: int) -> list[DocumentChunk]:
    rows = db.execute(
        """
        SELECT * FROM document_chunks
        WHERE document_id = ?
        ORDER BY chunk_index
        """,
        (document_id,),
    ).fetchall()
    return [_row_to_chunk(row) for row in rows]


def list_all_chunks(db: sqlite3.Connection) -> list[DocumentChunk]:
    rows = db.execute(
        """
        SELECT
            c.*,
            d.filename AS document_filename,
            d.suffix AS document_suffix,
            d.file_size AS document_file_size,
            d.text_length AS document_text_length,
            d.preview AS document_preview,
            d.stored_path AS document_stored_path,
            d.created_at AS document_created_at
        FROM document_chunks c
        JOIN documents d ON d.id = c.document_id
        ORDER BY c.document_id, c.chunk_index
        """
    ).fetchall()

    chunks: list[DocumentChunk] = []
    for row in rows:
        chunk = _row_to_chunk(row)
        chunk.document = Document(
            id=row["document_id"],
            filename=row["document_filename"],
            suffix=row["document_suffix"],
            file_size=row["document_file_size"],
            text_length=row["document_text_length"],
            preview=row["document_preview"],
            stored_path=row["document_stored_path"],
            created_at=row["document_created_at"],
        )
        chunks.append(chunk)

    return chunks
