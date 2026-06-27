import sys
from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Setup sys.path to resolve src directory correctly from project root
sys.path.append(str(Path(__file__).resolve().parents[2]))

from src.tutor.core import TutorRAG

app = FastAPI(
    title="Personal AI Tutor API"
)

# Instantiate the RAG helper
tutor = TutorRAG()


class TutorRequest(BaseModel):
    question: str
    subject: str = "ML"


@app.post("/ask")
def ask(request: TutorRequest):
    if not tutor.is_ollama_online():
        raise HTTPException(
            status_code=503,
            detail="Ollama service is currently offline. Please ensure Ollama is running."
        )

    try:
        # Validate subject path and index existence
        db_path = tutor.sanitize_subject_path(request.subject)
        if not db_path.exists():
            raise HTTPException(
                status_code=404,
                detail=f"No index found for subject '{request.subject}'."
            )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    result = tutor.ask(request.subject, request.question)
    return {
        "answer": result["answer"],
        "sources": result["sources"]
    }


@app.get("/health")
def health():
    return {
        "status": "running",
        "ollama_connected": tutor.is_ollama_online()
    }


@app.get("/")
def root():
    return {
        "status": "running"
    }