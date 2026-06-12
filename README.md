# Personal AI Tutor

A local-first Retrieval-Augmented Generation (RAG) learning platform that transforms textbooks, lecture notes, and study materials into an interactive AI tutor.

Unlike traditional AI chatbots, Personal AI Tutor grounds every answer in user-provided learning resources, reducing hallucinations and ensuring that explanations are based on authoritative study materials.

---

## Features

### Version 1 (Current)

* Local-first architecture
* PDF-based knowledge ingestion
* Subject-based organization
* Vector search using ChromaDB
* Local embeddings using Ollama
* Local LLM inference using Qwen
* Streamlit-based web interface
* Source-aware responses
* Hallucination-resistant answer generation
* Multi-subject support

### Planned Features

#### Version 2

* Structured lesson generation
* Topic teaching mode
* Quiz generation
* Answer evaluation
* Difficulty levels
* Learning roadmaps

#### Version 3

* Progress tracking
* Mastery scoring
* Personalized revision plans
* Weakness detection
* Adaptive learning paths

---

## Architecture

```text
PDF Textbooks
       │
       ▼
Document Loader
       │
       ▼
Text Chunking
       │
       ▼
Ollama Embeddings
(nomic-embed-text)
       │
       ▼
ChromaDB
(Vector Store)
       │
       ▼
Retriever
       │
       ▼
Qwen LLM
(Ollama)
       │
       ▼
Tutor Response
       │
       ▼
Streamlit UI
```

---

## Technology Stack

### Backend

* Python 3.12
* LangChain
* LangChain Chroma
* LangChain Ollama

### Vector Database

* ChromaDB

### Embedding Model

* nomic-embed-text

### Language Models

* Qwen3 8B
* Qwen3 14B

### User Interface

* Streamlit

### Document Processing

* PyPDF

---

## Project Structure

```text
personal-ai-tutor/
│
├── app.py
├── build_index.py
├── config.py
├── requirements.txt
│
├── knowledge/
│   ├── MachineLearning/
│   ├── Japanese/
│   ├── AWS/
│   └── Mathematics/
│
├── vector_db/
│
└── .venv/
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/personal-ai-tutor.git

cd personal-ai-tutor
```

### Create Virtual Environment

```bash
python -m venv .venv
```

Activate environment:

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / Mac

```bash
source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download and install:

https://ollama.com

Verify:

```bash
ollama list
```

---

## Download Models

### Embedding Model

```bash
ollama pull nomic-embed-text
```

### Tutor Model

```bash
ollama pull qwen3:8b
```

Optional:

```bash
ollama pull qwen3:14b
```

---

## Adding Learning Materials

Create a subject folder:

```text
knowledge/
└── newSubject/
```

Place PDF textbooks inside:

```text
knowledge/newSubject/
```

---

## Building the Knowledge Base

Run:

```bash
python build_index.py
```

Example:

```text
Enter subject folder path:
knowledge/MachineLearning
```

The system will:

1. Load PDFs
2. Extract text
3. Split text into chunks
4. Generate embeddings
5. Create Chroma vector database

Output:

```text
Loaded 1978 pages
Created 6012 chunks

Index build complete.
```

---

## Running the Tutor

Launch Streamlit:

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```

---

## Example Usage

### Question Answering

```text
What is Gradient Descent?
```

### Concept Clarification

```text
Explain Bias-Variance Tradeoff
```

### Research Learning

```text
Teach me Reinforcement Learning
```

---

## Hallucination Prevention

Personal AI Tutor is designed to minimize hallucinations.

### Grounded Retrieval

Answers are generated only from retrieved textbook content.

### Source Attribution

Every response includes source references.

### Context Validation

If insufficient evidence exists:

```text
I do not have sufficient information in the selected materials.
```

### Local Processing

No data is sent to external APIs.

---

## Supported Subjects

Examples:

```text
Machine Learning
Artificial Intelligence
Mathematics
Japanese
AWS
Distributed Systems
Cybersecurity
Cloud Computing
Research Papers
```

Any subject supported by PDF documents can be indexed.

---

## Future Roadmap

### V2

* Lesson Mode
* Quiz Generation
* Answer Evaluation
* Difficulty Levels
* Topic Roadmaps

### V3

* Learning Analytics
* Progress Tracking
* Personalized Revision
* Knowledge Graphs
* Adaptive Curriculum

### V4

* Multi-modal Learning
* Image Understanding
* Diagram Interpretation
* Formula Reasoning
* Research Assistant Mode

---

## Motivation

Modern AI systems often provide answers without grounding them in authoritative learning resources.

Personal AI Tutor aims to create a trustworthy, local-first educational assistant that:

* Learns from user-selected materials
* Reduces hallucinations
* Protects privacy
* Supports self-directed learning
* Operates fully offline

The long-term vision is a personalized educational platform capable of teaching any subject from a curated collection of books, notes, and research papers.

---

## License

MIT License

---

## Author

Porchezhian

Personal AI Tutor is an ongoing effort to build a local, privacy-preserving AI learning platform powered by Retrieval-Augmented Generation (RAG), local language models, and educational content selected by the learner.
