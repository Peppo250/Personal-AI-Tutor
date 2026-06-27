# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - 2026-06-27

This release represents a complete refactoring of the prototype, transitioning it into a secure, modular, tested, and containerized open-source repository.

### Added
- **Modular Architecture (`src/tutor/`)**: Extracted and unified embedding loading, vector database initialization, prompting, and LLM querying into a shared library.
- **FastAPI Backend Server (`src/api/`)**: Added API endpoint support `/ask` with Pydantic payload models. Added `/health` checks.
- **Robust Path Traversal Guards**: Added strict sanitization checks in the backend using resolved paths to verify folder structure boundaries.
- **Resilience Health Checks**: Implemented live checking to warn developers and users if the local Ollama connection goes offline.
- **Mock-Based Testing Suite (`tests/`)**: Developed tests for backend paths, traversal checks, and FastAPI integration status codes using `pytest` and `unittest.mock`.
- **Project Tool Configurations**: Created `pyproject.toml` and `.editorconfig` to enforce code quality styling (Ruff, pytest, and IDE preferences).
- **Environment Template (`.env.example`)**: Added environment configurations template for custom settings.
- **Docker Support (`Dockerfile`, `docker-compose.yml`)**: Added single-command container orchestration for API, Streamlit UI, and local volumes.
- **Automated CI/CD Workflows (`.github/workflows/ci.yml`)**: Added automated pull request checks for linting and testing.
- **License**: Released under the MIT license, with a dedicated `LICENSE` file.

### Changed
- **Folder Structure Reorganization**: Moved entrypoints and utilities to professional directories (`src/ui/`, `src/api/`, `scripts/`, and `data/` layout).
- **Deduplication CLI Ingestion**: Refactored `scripts/build_index.py` to prompt before clearing/overwriting existing databases, avoiding duplicate chunks.
- **Open-Source README**: Re-drafted the documentation with tool status badges, Mermaids architecture flow diagrams, API schemas, and FAQ questions.

### Removed
- **Unused Dependencies**: Pruned transitive libraries from `requirements.txt`.
- **Redundant Code**: Deleted root `config.py` bridge and duplicate logging print statements inside ingestion scripts.

### Fixed
- **Zero-Indexed Page Labels**: Normalised page numbers to human-friendly 1-indexed values.
