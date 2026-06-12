from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

from config import *
import os

os.environ["OLLAMA_HOST"] = "http://127.0.0.1:11434"

subject_folder = input(
    "Enter subject folder path: "
).strip()

folder = Path(subject_folder)

if not folder.exists():
    print("Folder does not exist.")
    raise SystemExit

documents = []

for pdf in folder.glob("*.pdf"):
    print(f"Loading {pdf.name}")

    loader = PyPDFLoader(str(pdf))
    pages = loader.load()

    for page in pages:
        page.metadata["source_file"] = pdf.name

    documents.extend(pages)

print(f"Loaded {len(documents)} pages")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
)

chunks = splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks")

embeddings = OllamaEmbeddings(
    model=EMBED_MODEL
)

db_path = Path(VECTOR_DB_DIR) / folder.name

vectordb = Chroma(
    persist_directory=str(db_path),
    embedding_function=embeddings
)

batch_size = 100

for i in range(0, len(chunks), batch_size):

    batch = chunks[i:i + batch_size]

    print(
        f"Embedding batch "
        f"{i//batch_size + 1}/"
        f"{(len(chunks)-1)//batch_size + 1}"
    )

    vectordb.add_documents(batch)

print()
print("Index build complete.")

print()
print("Index build complete.")
print(f"Saved to: {db_path}")