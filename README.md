# Personal AI Tutor

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110.0+-009688.svg?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35.0+-FF4B4B.svg?style=flat&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Ollama](https://img.shields.io/badge/Ollama-Local-black.svg)](https://ollama.com/)

A local-first, privacy-preserving Retrieval-Augmented Generation (RAG) learning platform that transforms your textbooks, lecture notes, and research papers into an interactive, local AI tutor.

---

## 💡 Overview

**Personal AI Tutor** allows you to learn any subject directly from authoritative textbooks and materials. By restricting LLM answers to retrieved content, it eliminates hallucinations and guarantees explanations are backed by specific page-level citations. The entire system runs **fully offline** on your local machine to keep your intellectual property private and free of external API fees.

---

## ✨ Features

* **🔒 Privacy First**: Runs entirely on your local machine using **Ollama** and **ChromaDB**—no data ever leaves your computer.
* **📚 Source Grounded**: Generates explanations only from retrieved passages, providing strict page citations (1-indexed matching physical book pages).
* **🌐 Double Interface**: Access through a clean **Streamlit Web UI** or a developer-ready **FastAPI REST API**.
* **⚡ Production Hardened**: Security guards prevent directory traversal attacks, and connectivity checks notify you if Ollama services go offline.
* **🧹 Smart Ingestion**: Ingests multiple PDFs recursively, and prevents data duplication via safe overwrite verification prompts.
* **🧪 Test Covered**: Built with a complete mock-based testing suite using `pytest`.

---

## 🛠️ Key Engineering Highlights

* **Defensive Path Resolution**: Subject folder parameters are securely resolved using absolute paths and validated against root database boundaries, preventing directory traversal vulnerabilities (OWASP IDOR).
* **Hallucination Prevention**: Integrated length-based context shields that automatically abort model requests if retrieved document data is insufficient, forcing the model to report missing information rather than hallucinating answers.
* **Deterministic Inference**: Configured model parameter constraints (`temperature = 0`) to enforce reliable, repeatable tutoring explanations grounded strictly in textbooks.
* **Mock-Isolated Integration Tests**: The unit testing suite decouples web API testing and core models from running instances of Ollama or Chroma, making it fast and easy to validate in continuous integration (CI) environments.

---

## 🏗️ Architecture

```mermaid
graph TD
    A[PDF Textbooks] -->|PDF Loader| B[Document Parsing]
    B -->|Recursive splitting| C[Chunks]
    C -->|Ollama Embeddings| D[(Chroma Vector Store)]
    
    E[User Query] -->|UI / API| F[Retriever]
    D -->|Similarity Search| F
    F -->|Context + Prompt| G[Ollama Chat LLM]
    G -->|Grounded Answer + Sources| H[Interactive Output]
```

---

## 📸 Screenshots

*Streamlit UI chat page and FastAPI interactive OpenAPI documentation placeholders:*

| Streamlit Chat UI | FastAPI Swagger Docs |
|:---:|:---:|
| ![Streamlit Interface](assets/ui_screenshot.png) | ![FastAPI Docs](assets/api_screenshot.png) |

---

## 🛠️ Technology Stack

* **Core**: Python 3.12+, LangChain (Chroma, Ollama integrations)
* **Databases**: ChromaDB (Vector Store)
* **Local Models**: `nomic-embed-text` (Embeddings), `qwen3:8b` (LLM)
* **Web Services**: Streamlit, FastAPI, Uvicorn, Pydantic (BaseSettings)
* **Processing**: PyPDF

---

## 📂 Project Structure

```text
personal-ai-tutor/
├── src/
│   ├── tutor/           # Core library: config, query, and path guards
│   ├── api/             # FastAPI backend app
│   └── ui/              # Streamlit frontend app
├── scripts/             # CLI indexing tools
├── tests/               # Pytest suite
├── data/                # Local data cache (Ignored by Git)
│   ├── knowledge/       # PDF materials organized by folder
│   └── vector_db/       # Chroma database SQLite files
├── docs/                # Project documentation
│   └── project_audit.md # Technical audit report
├── pyproject.toml       # Linter & formatter configs
├── Dockerfile           # Multi-stage container file
├── docker-compose.yml   # Multi-service configuration
└── requirements.txt     # Cleaned package manifest
```

---

## 🚀 Installation

### 1. Prerequisite: Set Up Ollama
1. Download and install **Ollama** from [ollama.com](https://ollama.com).
2. Pull the required embeddings and language models:
   ```bash
   ollama pull nomic-embed-text
   ollama pull qwen3:8b
   ```

### 2. Configure Environment
1. Clone the project repository:
   ```bash
   git clone https://github.com/your-username/personal-ai-tutor.git
   cd personal-ai-tutor
   ```
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   # Activate: Windows (PowerShell): .venv\Scripts\activate | Unix: source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🏁 Quick Start & Ingestion

### Step 1: Add Learning Materials
Create a subject directory under `data/knowledge` and add your PDF files:
```text
data/knowledge/
└── ML/
    ├── foundations_of_ml.pdf
    └── deep_learning_book.pdf
```

### Step 2: Index the Documents
Run the indexer CLI and enter your subject directory name:
```bash
python scripts/build_index.py
```
*Prompt:* `Enter subject folder name or path: ML`

---

## 🖥️ Usage Examples

### 1. Launch UI (Streamlit)
```bash
streamlit run src/ui/app.py
```
*Open `http://localhost:8501` to chat, select your subject in the sidebar, and ask questions.*

### 2. Launch API (FastAPI)
```bash
uvicorn src.api.main:app --reload
```
*Explore the endpoint definitions and schema docs at `http://localhost:8000/docs`.*

#### Query via cURL
```bash
curl -X 'POST' \
  'http://localhost:8000/ask' \
  -H 'Content-Type: application/json' \
  -d '{
  "question": "Explain Bias-Variance tradeoff",
  "subject": "ML"
}'
```

#### API Response Schema
```json
{
  "answer": "The bias-variance tradeoff is a key ML concept...",
  "sources": [
    {
      "source": "deep_learning_book.pdf",
      "page": 105
    }
  ]
}
```

---

## ❓ FAQ

**Q: Why does the tutor reply "I do not have sufficient information"?**  
A: To prevent hallucinations, the LLM is restricted from using outside knowledge. If the text passages retrieved from your local PDFs do not contain the answer, the LLM stops and displays this warning.

**Q: Can I run this with larger or different models?**  
A: Yes! Modify the `.env` settings or edit the values inside [src/tutor/config.py](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/src/tutor/config.py) to point to other Ollama models (e.g., `qwen3:14b`, `llama3`). Ensure you `ollama pull` the model first.

---

## 🗺️ Roadmap

* **V2**: Structured lesson outlines auto-generation, multi-subject comparisons, interactive quiz modes.
* **V3**: Learning progress mastery scoring, adaptive roadmaps based on weakness detection.
* **V4**: Multimodal RAG supporting image diagrams, graphs, and complex formula understanding.

---

## 🤝 Acknowledgements

* [LangChain](https://github.com/langchain-ai/langchain) for standardizing LLM orchestrations.
* [ChromaDB](https://github.com/chroma-core/chroma) for local vector indexing.
* [Ollama](https://github.com/ollama/ollama) for lightweight, local model serving.
