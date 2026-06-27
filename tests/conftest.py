import os

# Set testing environment variables before importing settings
os.environ["VECTOR_DB_DIR"] = "test_vector_db"
os.environ["OLLAMA_HOST"] = "http://mock-ollama:11434"
os.environ["LLM_MODEL"] = "mock-model"
os.environ["EMBED_MODEL"] = "mock-embed"
