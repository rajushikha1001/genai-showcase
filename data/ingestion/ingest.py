# data/ingestion/ingest.py
import glob
from backend.app.services.embeddings import embed
from backend.app.services.vectorstore import store

def ingest_folder(path="data/raw/*.txt"):
    files = glob.glob(path)
    docs = []
    for f in files:
        with open(f, "r", encoding="utf-8") as fh:
            docs.append(fh.read())
    embs = embed(docs)
    store.add(embs, docs)
    print(f"Ingested {len(docs)} docs.")

if __name__ == "__main__":
    ingest_folder()
