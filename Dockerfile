FROM python:3.12-slim

WORKDIR /app

# Install basic system build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source and application files
COPY src/ ./src/
COPY scripts/ ./scripts/
COPY config.py .

# Expose Streamlit (8501) and FastAPI (8000)
EXPOSE 8501
EXPOSE 8000
