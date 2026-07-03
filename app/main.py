from fastapi import FastAPI
from pydantic import BaseModel
from app.llm import chat

app = FastAPI(title="RAG Assistant")

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    answer: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(req: ChatRequest):
    answer = chat(req.message)
    return ChatResponse(answer=answer)