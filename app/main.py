from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class ChatRequest(BaseModel):
    question: str


@app.get("/health")
def health():
    return {"status": "ok", "service": "ai-intern-practice"}


@app.post("/chat")
def chat(request: ChatRequest):
    return {
        "question": request.question,
        "answer": "mock answer"
    }
