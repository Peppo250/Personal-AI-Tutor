from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    ollama_host: str = Field(
        default="http://localhost:11434",
        validation_alias="OLLAMA_HOST"
    )
    llm_model: str = Field(
        default="qwen3:8b",
        validation_alias="LLM_MODEL"
    )
    embed_model: str = Field(
        default="nomic-embed-text",
        validation_alias="EMBED_MODEL"
    )

    chunk_size: int = Field(
        default=800,
        validation_alias="CHUNK_SIZE"
    )
    chunk_overlap: int = Field(
        default=100,
        validation_alias="CHUNK_OVERLAP"
    )

    vector_db_dir: str = Field(
        default="data/vector_db",
        validation_alias="VECTOR_DB_DIR"
    )
    top_k: int = Field(
        default=5,
        validation_alias="TOP_K"
    )
    min_context_length: int = Field(
        default=500,
        validation_alias="MIN_CONTEXT_LENGTH"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
