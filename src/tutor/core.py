import urllib.request
from pathlib import Path
from typing import Any, Dict

from langchain_chroma import Chroma
from langchain_ollama import ChatOllama, OllamaEmbeddings

from src.tutor.config import settings


class TutorRAG:

    def __init__(self):
        self.embeddings = OllamaEmbeddings(
            model=settings.embed_model,
            base_url=settings.ollama_host
        )
        self.llm = ChatOllama(
            model=settings.llm_model,
            temperature=0,
            base_url=settings.ollama_host
        )

    def is_ollama_online(self) -> bool:
        """Checks if the local Ollama service is reachable."""
        try:
            with urllib.request.urlopen(
                settings.ollama_host,
                timeout=2
            ) as response:
                return response.status == 200
        except Exception:
            return False

    def sanitize_subject_path(self, subject: str) -> Path:
        """Resolves the subject folder and guards against path traversal."""
        base_dir = Path(settings.vector_db_dir).resolve()
        db_path = (base_dir / subject).resolve()

        if base_dir not in db_path.parents and db_path != base_dir:
            raise ValueError(
                "Access denied: Invalid subject path traversal detected."
            )

        return db_path

    def get_vector_db(self, subject: str) -> Chroma:
        """Retrieves the Chroma vector database instance for the subject."""
        db_path = self.sanitize_subject_path(subject)
        if not db_path.exists():
            raise FileNotFoundError(
                f"No index found for subject '{subject}'."
            )

        return Chroma(
            persist_directory=str(db_path),
            embedding_function=self.embeddings
        )

    def _retrieve_documents(self, subject: str, question: str) -> list:
        """Retrieves matching document chunks from the subject's vector store."""
        vectordb = self.get_vector_db(subject)
        retriever = vectordb.as_retriever(
            search_kwargs={"k": settings.top_k}
        )
        return retriever.invoke(question)

    def _extract_sources(self, docs: list) -> list:
        """Extracts unique source filenames and page numbers (1-indexed)."""
        sources = []
        seen = set()

        for doc in docs:
            source = doc.metadata.get("source_file", "Unknown")
            raw_page = doc.metadata.get("page", "?")

            # PyPDF is 0-indexed; convert to 1-indexed for display
            if isinstance(raw_page, int):
                display_page = raw_page + 1
            else:
                try:
                    display_page = int(raw_page) + 1
                except Exception:
                    display_page = raw_page

            key = f"{source}-{display_page}"
            if key in seen:
                continue
            seen.add(key)

            sources.append(
                {
                    "source": source,
                    "page": display_page
                }
            )
        return sources

    def ask(
        self,
        subject: str,
        question: str
    ) -> Dict[str, Any]:
        """Performs RAG query against local documents.

        Returns:
            dict: {
                "answer": str,
                "sources": [{"source": str, "page": int/str}],
                "insufficient_context": bool
            }
        """
        if not question.strip():
            return {
                "answer": "Please ask a valid question.",
                "sources": [],
                "insufficient_context": True
            }

        try:
            docs = self._retrieve_documents(subject, question)
        except ValueError as e:
            return {
                "answer": str(e),
                "sources": [],
                "insufficient_context": True
            }
        except FileNotFoundError:
            return {
                "answer": "I do not have sufficient information in the selected materials.",
                "sources": [],
                "insufficient_context": True
            }

        context = "\n\n".join(
            doc.page_content
            for doc in docs
        )

        if len(context) < settings.min_context_length:
            return {
                "answer": "I do not have sufficient information in the selected materials.",
                "sources": [],
                "insufficient_context": True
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

{question}
"""

        response = self.llm.invoke(prompt)
        sources = self._extract_sources(docs)

        return {
            "answer": response.content,
            "sources": sources,
            "insufficient_context": False
        }
