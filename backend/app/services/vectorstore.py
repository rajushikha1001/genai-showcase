# backend/app/services/vectorstore.py
import faiss, numpy as np

class VectorStore:
    def __init__(self, dim: int):
        self.index = faiss.IndexFlatIP(dim)
        self.docs: list[str] = []

    def add(self, embeddings: list[list[float]], docs: list[str]):
        self.docs.extend(docs)
        arr = np.array(embeddings).astype("float32")
        self.index.add(arr)

    def search(self, query_emb: list[float], k: int = 5):
        q = np.array([query_emb]).astype("float32")
        scores, idxs = self.index.search(q, k)
        results = [(self.docs[i], float(scores[0][j])) for j, i in enumerate(idxs[0])]
        return results

store = VectorStore(dim=384)
