import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    llm_model = os.getenv("LLM_MODEL", "llama3.1:8b")
    llm_host = os.getenv("LLM_HOST", "http://localhost:11434")
    fake_store_host = os.getenv("FAKE_STORE_HOST", "https://api.escuelajs.co/api/v1")