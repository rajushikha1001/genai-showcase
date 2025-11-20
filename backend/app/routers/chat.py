# backend/app/routers/chat.py
from fastapi import APIRouter
from pydantic import BaseModel
from ..services.llm import chat

router = APIRouter()

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: list[ChatMessage]

@router.post("")
async def chat_endpoint(req: ChatRequest):
    content = await chat([m.dict() for m in req.messages])
    return {"content": content}
