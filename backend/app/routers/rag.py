# backend/app/routers/rag.py
from fastapi import APIRouter
from pydantic import BaseModel
from ..services.embeddings import embed
from ..services.vectorstore import store
from ..services.llm import chat

router = APIRouter()

class RAGQuery(BaseModel):
    question: str

@router.post("/query")
async def rag_query(req: RAGQuery):
    q_emb = embed([req.question])[0]
    docs = store.search(q_emb, k=5)
    context = "\n\n".join([f"- {d[0]}" for d in docs])
    messages = [
        {"role": "user", "content": f"Use context to answer:\n{context}\n\nQuestion: {req.question}"}
    ]
    answer = await chat(messages, system="You ground answers in provided context. If unsure, say so.")
    return {"answer": answer, "sources": [d[0] for d in docs]}
