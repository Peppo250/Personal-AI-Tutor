from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

from langchain_chroma import Chroma
from langchain_ollama import (
    ChatOllama,
    OllamaEmbeddings,
)

from config import *

app = FastAPI(
    title="Personal AI Tutor API"
)


class TutorRequest(BaseModel):
    question: str
    subject: str = "ML"


embeddings = OllamaEmbeddings(
    model=EMBED_MODEL
)


@app.post("/ask")
def ask(request: TutorRequest):

    db_path = (
        Path(VECTOR_DB_DIR)
        / request.subject
    )

    if not db_path.exists():

        return {
            "answer":
            f"No index found for {request.subject}"
        }

    vectordb = Chroma(
        persist_directory=str(db_path),
        embedding_function=embeddings
    )

    retriever = vectordb.as_retriever(
        search_kwargs={"k": TOP_K}
    )

    docs = retriever.invoke(
        request.question
    )

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    if len(context) < MIN_CONTEXT_LENGTH:

        return {
            "answer":
            "I do not have sufficient information in the selected materials."
        }

    prompt = f"""
You are an educational tutor.

IMPORTANT RULES:

1. Answer ONLY using the provided context.
2. Never use outside knowledge.
3. If answer is not contained in context, reply:

I do not have sufficient information in the selected materials.

4. Cite sources.

CONTEXT:

{context}

QUESTION:

{request.question}
"""

    llm = ChatOllama(
        model=LLM_MODEL,
        temperature=0
    )

    response = llm.invoke(
        prompt
    )

    sources = []

    seen = set()

    for doc in docs:

        source = doc.metadata.get(
            "source_file",
            "Unknown"
        )

        page = doc.metadata.get(
            "page",
            "?"
        )

        key = f"{source}-{page}"

        if key in seen:
            continue

        seen.add(key)

        sources.append(
            {
                "source": source,
                "page": page
            }
        )

    return {
        "answer": response.content,
        "sources": sources
    }


@app.get("/")
def root():

    return {
        "status": "running"
    }