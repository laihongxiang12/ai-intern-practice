from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import init_db
from app.routers import chat, documents, health


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="AI Intern Practice API",
    description="文档管理与本地 RAG 问答练习项目",
    version="0.2.0",
    lifespan=lifespan,
)

app.include_router(health.router)
app.include_router(documents.router)
app.include_router(chat.router)
