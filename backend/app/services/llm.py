# backend/app/services/llm.py
from typing import List, Dict
from .filters import safe_content
from ..config import settings
import httpx

SYSTEM_DEFAULT = "You are a helpful assistant. Be concise and grounded."

async def call_openai(messages: List[Dict], model="gpt-4o-mini"):
    async with httpx.AsyncClient(timeout=60) as client:
        r = await client.post(
            "https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {settings.OPENAI_API_KEY}"},
            json={"model": model, "messages": messages}
        )
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]

async def chat(messages: List[Dict], system: str = SYSTEM_DEFAULT):
    messages = [{"role": "system", "content": system}] + messages
    if not safe_content(messages):
        return "Content blocked by policy."
    if settings.LLM_PROVIDER == "openai":
        return await call_openai(messages)
    # Add additional providers here similarly (cohere, anthropic).
    return "Provider not configured."
