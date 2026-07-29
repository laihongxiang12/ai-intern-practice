from dataclasses import dataclass
import sqlite3

from app import crud
from app.config import DEFAULT_TOP_K
from app.models import DocumentChunk
from app.services.embeddings import (
    cosine_similarity,
    deserialize_embedding,
    embed_text,
)


@dataclass
class RetrievedChunk:
    chunk: DocumentChunk
    score: float


def retrieve_relevant_chunks(
    db: sqlite3.Connection,
    question: str,
    *,
    top_k: int = DEFAULT_TOP_K,
) -> list[RetrievedChunk]:
    query_embedding = embed_text(question)
    scored_chunks: list[RetrievedChunk] = []

    for chunk in crud.list_all_chunks(db):
        chunk_embedding = deserialize_embedding(chunk.embedding)
        score = cosine_similarity(query_embedding, chunk_embedding)
        scored_chunks.append(RetrievedChunk(chunk=chunk, score=score))

    scored_chunks.sort(key=lambda item: item.score, reverse=True)
    return scored_chunks[:top_k]


def build_prompt(question: str, retrieved_chunks: list[RetrievedChunk]) -> str:
    context = "\n\n".join(
        f"[source {index}] {item.chunk.content}"
        for index, item in enumerate(retrieved_chunks, start=1)
    )
    return f"请基于以下资料回答问题。\n\n资料：\n{context}\n\n问题：{question}"


def generate_mock_answer(question: str, retrieved_chunks: list[RetrievedChunk]) -> str:
    if not retrieved_chunks:
        return "当前知识库里还没有可检索的文档，请先上传文档。"

    best_chunk = retrieved_chunks[0].chunk.content[:160]
    return (
        "这是基于本地文档检索生成的模拟回答。"
        f"你的问题是：{question}。"
        f"最相关的资料片段是：{best_chunk}"
    )


class SimpleRAGChain:
    """一个轻量 RAG Chain，后续可以替换成 LangChain Runnable。"""

    def __init__(self, db: sqlite3.Connection):
        self.db = db

    def invoke(self, question: str, *, top_k: int = DEFAULT_TOP_K) -> dict:
        retrieved_chunks = retrieve_relevant_chunks(self.db, question, top_k=top_k)
        return {
            "question": question,
            "prompt": build_prompt(question, retrieved_chunks),
            "answer": generate_mock_answer(question, retrieved_chunks),
            "retrieved_chunks": retrieved_chunks,
        }
