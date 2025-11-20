# backend/app/services/embeddings.py
from sentence_transformers import SentenceTransformer

_model = None
def get_model(name: str):
    global _model
    if _model is None:
        _model = SentenceTransformer(name)
    return _model

def embed(texts: list[str]) -> list[list[float]]:
    model = get_model("sentence-transformers/all-MiniLM-L6-v2")
    return model.encode(texts, convert_to_numpy=False)
