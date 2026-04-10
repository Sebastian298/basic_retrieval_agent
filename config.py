import os
from dotenv import load_dotenv

class Config:
    llm_model=os.getenv("LLM_MODEL")
    llm_host = os.getenv("LLM_HOST")
    fake_store_host = os.getenv("FAKE_STORE_HOST")