# backend/tests/test_rag.py
import pytest
from backend.app.routers.rag import rag_query
from pydantic import BaseModel

class Req(BaseModel):
    question: str

@pytest.mark.asyncio
async def test_rag_query():
    resp = await rag_query(Req(question="What documents were ingested?"))
    assert "answer" in resp
