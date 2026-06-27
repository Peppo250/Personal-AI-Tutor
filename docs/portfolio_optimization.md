# Portfolio Optimization Guide: Personal AI Tutor

This guide outlines recommendations to make the **Personal AI Tutor** repository stand out to graduate admissions committees and technical recruiters. It details GitHub settings updates, technical positioning, and engineering highlights that demonstrate software maturity.

---

## 1. GitHub Metadata & Settings

To ensure the repository is discoverable and immediately communicates its technical depth, configure the following metadata on your GitHub repository page:

### 📝 Repository Description
Update the repository's short description header to:
> *Privacy-preserving, offline Retrieval-Augmented Generation (RAG) learning platform using FastAPI, Streamlit, ChromaDB, and local Ollama LLMs.*
* **Why**: It packs all core technical keywords (RAG, FastAPI, Streamlit, ChromaDB, Ollama) that recruiters query for.

### 🏷️ Repository Topics
Add these tags under the "Settings > Topics" section to increase repository SEO:
`rag`, `retrieval-augmented-generation`, `fastapi`, `streamlit`, `chromadb`, `ollama`, `local-llm`, `privacy-first`, `artificial-intelligence`, `nlp`, `software-engineering`, `python3`

---

## 2. Technical Positioning for Admissions & Recruiters

Both graduate committees and tech recruiters look for **engineering trade-offs**, **security awareness**, and **system resilience**. Highlight these aspects in your interviews or project write-ups:

### 🛡️ Security & Boundary Validation
* **What We Did**: Implemented path traversal checks on file lookups by resolving paths to absolute formats and asserting parent directory boundaries.
* **Admissions Angle**: Demonstrates defensive programming practices and awareness of common vulnerabilities (OWASP Top 10: Path Traversal/Insecure Direct Object References).

### 🧠 Hallucination Mitigation (System Engineering)
* **What We Did**: Configured strict zero-temperature constraints for deterministic outputs and added length-based context validation filters before prompting the LLM.
* **Recruiter Angle**: Shows practical domain knowledge of LLM application design, moving beyond generic wrapper apps into reliable, deterministic RAG orchestration.

### 📐 User-Centric Data Alignment
* **What We Did**: Resolved the mismatch between raw document parser structures (0-indexed metadata) and textbook formatting (1-indexed physical pages).
* **Admissions Angle**: Demonstrates attention to data quality and parsing pipelines, highlighting that software engineering is not just about model inference, but data cleanups.

---

## 3. Recommended README Additions

To show off these highlights, consider adding a **"Key Engineering Highlights"** section directly to the [README.md](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/README.md) file:

```markdown
## 🛠️ Engineering Highlights

* **Defensive Path Resolution**: Subject indices are resolved to absolute paths on the server and validated against the parent directory to prevent Directory Traversal attacks (OWASP IDOR).
* **Hallucination Shields**: Inferences are blocked if context retrieval fails to meet minimum length thresholds, preventing the LLM from fabricating facts.
* **Deterministic Configuration**: Instantiates models with a `temperature = 0` setting to guarantee consistent explanations from textbooks.
* **Mock-Based API Validation**: Custom unit tests isolate endpoints from network sockets and embedding servers, ensuring local tests run fast and fully offline.
```
