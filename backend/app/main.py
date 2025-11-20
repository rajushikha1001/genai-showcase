# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import chat, rag, vision, audio

app = FastAPI(title="GenAI Showcase")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)

app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(rag.router, prefix="/api/rag", tags=["rag"])
app.include_router(vision.router, prefix="/api/vision", tags=["vision"])
app.include_router(audio.router, prefix="/api/audio", tags=["audio"])
