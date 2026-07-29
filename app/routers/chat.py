from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.rag import SimpleRAGChain


router = APIRouter(tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    result = SimpleRAGChain(db).invoke(request.question, top_k=request.top_k)

    sources = [
        {
            "document_id": item.chunk.document_id,
            "document_name": item.chunk.document.filename if item.chunk.document else "",
            "chunk_id": item.chunk.id,
            "chunk_index": item.chunk.chunk_index,
            "score": round(item.score, 4),
            "content_preview": item.chunk.content[:160],
        }
        for item in result["retrieved_chunks"]
    ]

    return {
        "question": request.question,
        "answer": result["answer"],
        "sources": sources,
    }
