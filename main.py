from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="My AI Agent API",
    version="1.0.0"
)


class AgentRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "My AI Agent is online!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/ask")
def ask_agent(request: AgentRequest):

    return {
        "question": request.question,
        "answer": f"AI Agent received: {request.question}"
    }