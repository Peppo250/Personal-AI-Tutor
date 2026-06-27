# Deployment Guide

This document describes how to deploy the **Personal AI Tutor** using Docker, Docker Compose, or as standalone services on a server.

---

## 1. Docker Compose Deployment (Recommended)

Docker Compose orchestrates both the Streamlit UI and the FastAPI backend, making it the easiest way to launch the services together.

### Run Containers
From the repository root, build and run the services:
```bash
docker compose up --build
```
* **API Portal**: [http://localhost:8000](http://localhost:8000)
* **Tutor UI**: [http://localhost:8501](http://localhost:8501)

### Networking: Accessing Host Ollama
Because language models are large (often multiple gigabytes), downloading them inside Docker containers is not recommended. The containers are configured to communicate with the Ollama instance running on the **host machine** via:
* **Host Address**: `http://host.docker.internal:11434`

Ensure Ollama is running on the host machine and is configured to accept remote requests:
* **Windows/macOS**: Ollama automatically accepts connections on `localhost`.
* **Linux**: Set `OLLAMA_HOST=0.0.0.0` in the Ollama service configuration.

---

## 2. Dockerfile Configurations

The project contains a [Dockerfile](file:///C:/Users/Porchezhian/Documents/Github%20Local/personal-ai-tutor/Dockerfile) using a lightweight Python image. 

* The source directory `src/`, scripts `scripts/`, requirements, and basic configuration are copied inside `/app`.
* Ports `8501` (Streamlit) and `8000` (FastAPI) are exposed.

To run a single service container:
```bash
# Build
docker build -t personal-ai-tutor .

# Run FastAPI backend container
docker run -p 8000:8000 -e OLLAMA_HOST=http://host.docker.internal:11434 personal-ai-tutor uvicorn src.api.main:app --host 0.0.0.0 --port 8000
```

---

## 3. Production Deployment Considerations

When hosting the application in a public or production cloud environment:

1. **API Security**: The FastAPI backend does not include authentication. If exposing the API publicly, place it behind an API Gateway, Nginx reverse proxy with Basic/OAuth authentication, or implement authentication middlewares.
2. **Reverse Proxy (Nginx)**: Configure Nginx to forward requests to Streamlit (port 8501) and FastAPI (port 8000). Ensure WebSocket support is enabled in Nginx for Streamlit:
   ```nginx
   proxy_http_version 1.1;
   proxy_set_header Upgrade $http_upgrade;
   proxy_set_header Connection "upgrade";
   ```
3. **Data Persistence**: Ensure the `data/` directory is mounted to a persistent volume (e.g. cloud storage or Docker volume) so vector indices and knowledge bases are not destroyed when containers restart.
