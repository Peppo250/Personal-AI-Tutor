# System Architecture

This document describes the internal architecture of the **Personal AI Tutor**, including details on document ingestion, retrieval mechanisms, prompt design, and system boundaries.

---

## 1. System Overview

The application utilizes a Retrieval-Augmented Generation (RAG) architecture built entirely with local-first components to ensure complete privacy and remove external API dependencies. 

```mermaid
graph TD
    subgraph Ingestion
        A[PDF Textbooks] -->|PyPDF Loader| B[PyPDF Parsing]
        B -->|Recursive Splitting| C[Text Chunks]
        C -->|Ollama Embeddings nomic| D[(Chroma Vector DB)]
    end
    
    subgraph Retrieval & Inference
        E[User Question] -->|Streamlit / FastAPI| F[Retriever]
        D -->|Vector Similarity Search| F
        F -->|Prompt Context Formulation| G[Ollama Chat LLM qwen]
        G -->|Citations Parsing| H[Grounded Explanation]
    end
```

---

## 2. Ingestion Pipeline

Ingestion is handled offline via the command-line utility [scripts/build_index.py](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/scripts/build_index.py):

1. **Document Loading**: Textbooks and study materials (in PDF format) are parsed using `PyPDFLoader`. Metadata (such as file names and 0-indexed page numbers) is attached to each parsed page.
2. **Text Chunking**: Pages are parsed into overlapping chunks using the `RecursiveCharacterTextSplitter`.
   * **Chunk Size**: `800` characters (customizable in settings).
   * **Chunk Overlap**: `100` characters (prevents loss of context at chunk boundaries).
3. **Vector Generation**: Text chunks are converted into dense vector embeddings using Ollama's `nomic-embed-text` model.
4. **Vector Storage**: Embeddings and matching text/metadata are persisted locally under `data/vector_db/<subject_name>` in Chroma DB format.

---

## 3. Query & Retrieval Workflow

Queries flow through the unified RAG class `TutorRAG` in [src/tutor/core.py](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/src/tutor/core.py):

1. **Similarity Search**: The user query is vectorized, and Chroma performs a cosine-similarity search to retrieve the top `k` chunks (default `k = 5`).
2. **Context Compilation**: The retrieved chunks are concatenated with double newlines. If the total length of the context is less than `500` characters (defined in `MIN_CONTEXT_LENGTH`), the query is flagged as having "insufficient context" and is rejected before LLM inference to prevent hallucinations.
3. **Prompt Formulation**: The query and retrieved context are merged into a strict instruction-based prompt template:
   * **Rule 1**: Answer *only* using the provided context.
   * **Rule 2**: Never use outside knowledge.
   * **Rule 3**: Output *"I do not have sufficient information in the selected materials"* if the answer is missing from the context.
4. **Inference**: The compiled prompt is sent locally to Ollama's `qwen3:8b` model with a temperature of `0` (enforcing deterministic outputs).
5. **Citations Extraction**: The system parses the source metadata from the retrieved chunks. The raw 0-indexed page numbers are converted to 1-indexed integers for human readability.

---

## 4. Security Model

The system runs entirely inside the local user environment, exposing endpoints via FastAPI and Streamlit. To prevent directory traversal and arbitrary reading of directories on the host system:

* All requests specify a `subject` name (e.g. `ML`).
* The system resolves the absolute path of `data/vector_db/<subject>`.
* The resolved path is verified to ensure it resides inside the parent `data/vector_db/` directory boundary. If directory traversal characters (e.g., `../`) resolve to a location outside the directory boundary, the request is blocked and raises a `ValueError` (API returns HTTP 400 Bad Request).
