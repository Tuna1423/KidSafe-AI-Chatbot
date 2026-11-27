
from fastapi import FastAPI
from app.api.chat import router as chat_router

app = FastAPI(
    title="KidSafe AI Chatbot",
    description="A child-friendly AI chatbot with safety guardrails.",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to KidSafe AI Chatbot!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "KidSafe AI Chatbot"
    }

app.include_router(chat_router)