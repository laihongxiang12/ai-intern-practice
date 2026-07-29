from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=1, examples=["什么是 RAG？"])
    top_k: int = Field(default=3, ge=1, le=10, description="返回的相关 chunk 数量")


class SourceChunk(BaseModel):
    document_id: int
    document_name: str
    chunk_id: int
    chunk_index: int
    score: float
    content_preview: str


class ChatResponse(BaseModel):
    question: str
    answer: str
    sources: list[SourceChunk]

