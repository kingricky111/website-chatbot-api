from fastapi import FastAPI
from pydantic import BaseModel
from app.rag import answer_question

app = FastAPI(title="Portfolio Chatbot API")


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def health_check():
    return {"status": "ok"}


@app.post("/chatbot-api/chat")
def chat(request: ChatRequest):
    answer = answer_question(request.message)
    return {"answer": answer}