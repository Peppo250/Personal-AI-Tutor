# Developer Guide

This document describes how to set up the development environment, run servers, execute tests, and run linting checks.

---

## 1. Setup Local Development Environment

Ensure you have **Python 3.12+** and **Ollama** installed on your system.

### Create and Activate Virtual Environment
```bash
python -m venv .venv
```
* **Windows (PowerShell)**: `.venv\Scripts\activate`
* **Linux/macOS**: `source .venv/bin/activate`

### Install Dependencies
Install all package dependencies including those required for testing:
```bash
pip install -r requirements.txt
pip install pytest ruff
```

---

## 2. Running the Servers Locally

### Running the API Backend (FastAPI)
Start the FastAPI server with auto-reload enabled:
```bash
uvicorn src.api.main:app --reload --host 127.0.0.1 --port 8000
```
* Interactive documentation (Swagger) is available at: [http://localhost:8000/docs](http://localhost:8000/docs)
* Health check endpoint: `http://localhost:8000/health`

### Running the User Interface (Streamlit)
Start the web interface:
```bash
streamlit run src/ui/app.py --server.port 8501 --server.address 127.0.0.1
```
* The UI will open automatically in your browser at: [http://localhost:8501](http://localhost:8501)

---

## 3. Running Tests

The test suite resides in the `tests/` directory and utilizes `pytest`. All tests are isolated using mock objects and do not require Ollama or local vector databases to be online.

Execute the test suite:
```bash
python -m pytest
```

Configuration variables for tests are loaded automatically from [tests/conftest.py](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/tests/conftest.py).

---

## 4. Linting and Code Styling

Code formatting and style rules are configured in [pyproject.toml](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/pyproject.toml) and [.editorconfig](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/.editorconfig).

### Linting check
Run Ruff to check style and programming bugs:
```bash
ruff check .
```

### Automatic formatting fix
Instruct Ruff to automatically fix restructurable issues:
```bash
ruff check . --fix
```
