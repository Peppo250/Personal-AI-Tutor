# Repository Audit: Personal AI Tutor

This document contains a complete technical audit of the **Personal AI Tutor** repository. It evaluates the project quality, folder structure, code organization, security posture, dependency management, testing, and overall readiness as a professional GitHub portfolio project.

---

## 1. Executive Summary

The **Personal AI Tutor** is a local-first Retrieval-Augmented Generation (RAG) learning platform utilizing FastAPI for backend services, Streamlit for the user interface, ChromaDB for vector storage, and Ollama for embeddings and LLM inference.

While the project is conceptually sound and provides a working foundation for local RAG, it exhibits several architectural issues, code duplication, security vulnerabilities (Path Traversal), dependency bloat, and a total lack of automated testing or CI/CD pipelines. Addressing these issues will transition this project from a prototype into a production-grade, portfolio-ready repository.

---

## 2. Strengths

- **Local-First & Privacy-Focused**: Excellent architectural choice to use Ollama (`nomic-embed-text` and `qwen3`) and ChromaDB locally, ensuring complete privacy.
- **Clean Git Hygiene**: The `.gitignore` file is exceptionally well-configured. Heavy model data, temporary SQLite databases (`vector_db/`), virtual environments (`.venv/`), and raw PDF documents (`knowledge/`) are correctly excluded from version control.
- **Detailed README**: The [README.md](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/README.md) is structured, features an ASCII architecture diagram, and provides clear steps to set up Ollama and download models.
- **API and UI Separation**: Splitting the Streamlit frontend from a FastAPI backend is a good design choice, allowing for separate scaling and integrations.

---

## 3. Weaknesses

- **Severe Code Duplication**: Almost the entire RAG pipeline—including embeddings initialization, Chroma database loading, retriever invoking, context filtering, prompt templating, and Ollama chat model calls—is duplicated line-for-line between [app.py](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/app.py) and [api/main.py](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/api/main.py).
- **No Modular Structure**: The project lacks a shared library package. There is no `src/` directory to encapsulate the core RAG logic.
- **PEP 8 Deviations & Wildcard Imports**: 
  - Both frontend and backend use `from config import *`. Wildcard imports pollute the namespace and make tracing variables difficult.
  - The codebase has zero type hinting or function-level docstrings, reducing readability and maintainability.
- **Lack of connection resilience**: If the Ollama server is offline or the models aren't pulled yet, both the Streamlit app and FastAPI will crash with raw socket connection errors. There is no fallback or friendly user message.
- **Dumb Retrieval on Greetings**: If a user says "Hello" or "Who are you?", the system performs vector search for those terms. It either fails because context length is `< 500` characters, or retrieves irrelevant textbook chunks and answers incorrectly.

---

## 4. High-Priority Issues (Must Fix First)

### ⚠️ Security: Directory Traversal Vulnerability
In [api/main.py](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/api/main.py#L32-L35):
```python
db_path = (
    Path(VECTOR_DB_DIR)
    / request.subject
)
```
Because the `subject` string is accepted directly from user input without validation, a malicious client could pass a relative path containing directory traversal sequences (e.g., `subject: "../../some-sensitive-dir"`). This allows checking folder existence and initializing database configurations outside the intended `vector_db` directory.
- **Fix**: Sanitize the path using `.resolve()` and verify that the resulting path is a subdirectory of the absolute path of `VECTOR_DB_DIR`.

### 📦 Missing Dependency in Requirements
The file `requirements.txt` is missing `langchain-chroma`, which is imported in [app.py](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/app.py#L5), [api/main.py](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/api/main.py#L6), and [build_index.py](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/build_index.py#L6).
- **Fix**: Add `langchain-chroma` to requirements.

### 🧹 Bloated Dependencies
The `requirements.txt` appears to be a raw output of `pip freeze`. It includes a massive list of transitive packages (such as `kubernetes`, `gitdb`, `GitPython`, `langgraph`, `pandas`, `pyarrow`) that are completely unused by this project.
- **Fix**: Prune `requirements.txt` to only include direct dependencies, and lock transitive dependencies using a modern tool or structured format.

---

## 5. Medium-Priority Issues

### 🔄 Ingestion Duplication Bug
In [build_index.py](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/build_index.py#L53-L70), re-running the script on an already-indexed folder will append all documents again rather than overwriting or updating the database. This duplicates the text chunks in the database and causes retrieval quality to degrade due to redundant results.
- **Fix**: Implement an overwrite flag or delete the existing DB folder if a rebuild is requested.

### 🔌 Inconsistent configurations & hardcoding
In [build_index.py](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/build_index.py#L11):
`os.environ["OLLAMA_HOST"] = "http://127.0.0.1:11434"` is hardcoded. This environment variable is not set in `app.py` or `api/main.py`. If Ollama is running on a different port or server, `build_index.py` will point to one location while the UI and API will look at the default `http://localhost:11434` (which might fail in WSL, Docker, or remote environments).
- **Fix**: Move `OLLAMA_HOST` into `config.py` (or load it from environment variables via `python-dotenv` or `pydantic-settings`).

---

## 6. Low-Priority Improvements

### 🖨️ Redundant Code
In [build_index.py](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/build_index.py#L73-L77), there are duplicate print statements:
```python
print("Index build complete.")

print()
print("Index build complete.")
print(f"Saved to: {db_path}")
```
- **Fix**: Remove the first print statement.

### 📑 Zero-Indexed Page Numbers
When showing sources, the application displays raw `page` metadata. PyPDFLoader counts pages starting at `0`, meaning page 0 represents page 1 of the textbook.
- **Fix**: Format page outputs to display `page + 1` for human-readable numbers.

### 📜 Missing Project Meta Files
The repository states it uses the MIT License, but there is no `LICENSE` file in the root. A `.env.example` file is also missing, which is standard practice to help other developers configure the local environment.

---

## 7. Folder Structure Optimization

The current structure is:
```text
personal-ai-tutor/
├── app.py
├── build_index.py
├── config.py
├── requirements.txt
├── api/
│   └── main.py
```

A much cleaner, professional, and standard repository layout is:
```text
personal-ai-tutor/
├── src/
│   ├── tutor/
│   │   ├── __init__.py
│   │   ├── config.py        # central configurations, dot-env integration
│   │   ├── core.py          # shared RAG functions (embeddings, chroma, LLM)
│   │   └── utils.py         # sanitization, page formatting, Ollama status checks
│   ├── api/
│   │   ├── __init__.py
│   │   └── main.py          # imports core.py logic
│   └── ui/
│       └── app.py           # imports core.py logic
├── tests/                   # unit and integration tests
│   ├── __init__.py
│   ├── test_core.py
│   └── test_api.py
├── build_index.py           # CLI entry point to ingest data
├── .env.example
├── LICENSE
├── requirements.txt
└── pyproject.toml           # tool configs (ruff, black, pytest)
```

---

## 8. Action Plan

To systematically improve this project without breaking current features, the following phased plan is recommended:

### Phase 1: Security & Dependency Fixes (Immediate)
1. **Sanitize Subject Input**: Implement directory traversal checks in `api/main.py` using absolute path resolution.
2. **Fix `requirements.txt`**: Add `langchain-chroma` and prune the dependency list down to actual requirements.
3. **Add Missing Licenses & Config templates**: Create a `LICENSE` file (MIT) and a `.env.example` file.

### Phase 2: Refactoring & De-duplication
4. **Create a Unified RAG Library**: Move the core LLM and vector store logic into a shared module.
5. **Update Frontend & Backend**: Refactor both `app.py` and `api/main.py` to import and use the shared module.
6. **Move Configurations**: Implement clean configuration loading (using `pydantic-settings` or simple env loaders) to unify Ollama hosts and model parameters.

### Phase 3: Ingestion & Resilience Upgrades
7. **Fix `build_index.py`**: Clean up duplicate logs and add a safe database overwrite mechanism (confirming before deleting).
8. **Add Health Checks**: Add an Ollama connectivity check during startup to verify the service is running and required models are pulled.
9. **Zero-indexing correction**: Format the page number outputs in both FastAPI and Streamlit to display as 1-indexed.

### Phase 4: Quality & Portfolio Readiness
10. **Add Testing Suite**: Add `pytest` tests to verify text processing, RAG parameters, and API routes.
11. **Tool Configurations**: Add a `pyproject.toml` file to configure python code quality tools (like `ruff` or `black`).
12. **Containerization**: Create a `Dockerfile` and `docker-compose.yml` to orchestrate FastAPI, Streamlit, and optionally Ollama.
13. **Add CI/CD Pipeline**: Add a GitHub Action workflow to automatically run tests and linters.
