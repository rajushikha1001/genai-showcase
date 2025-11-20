# backend/tests/test_chat.py
import pytest
from backend.app.services.llm import chat

@pytest.mark.asyncio
async def test_basic_chat():
    res = await chat([{"role":"user","content":"Say hello in one sentence."}])
    assert isinstance(res, str) and len(res) > 0
