# backend/app/config.py
import os
from dotenv import load_dotenv
load_dotenv()

class Settings:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    COHERE_API_KEY = os.getenv("COHERE_API_KEY")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    VECTOR_DB_URL = os.getenv("VECTOR_DB_URL", "postgresql://localhost:5432/genai")
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openai")
    RATE_LIMIT_RPM = int(os.getenv("RATE_LIMIT_RPM", "120"))

settings = Settings()
