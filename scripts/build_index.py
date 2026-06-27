import sys
from pathlib import Path
import shutil

# Setup sys.path to resolve src directory correctly from project root
sys.path.append(str(Path(__file__).resolve().parents[1]))

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

from src.tutor.config import settings

subject_folder = input(
    "Enter subject folder name or path: "
).strip()

folder = Path(subject_folder)

# Try resolving relative to data/knowledge/ if the literal path does not exist
if not folder.exists():
    fallback_folder = Path("data/knowledge") / subject_folder
    if fallback_folder.exists():
        folder = fallback_folder

if not folder.exists():
    print(f"Folder '{subject_folder}' does not exist.")
    raise SystemExit

documents = []

for pdf in folder.glob("*.pdf"):
    print(f"Loading {pdf.name}")

    loader = PyPDFLoader(str(pdf))
    pages = loader.load()

    for page in pages:
        page.metadata["source_file"] = pdf.name

    documents.extend(pages)

if not documents:
    print(f"No PDF documents found in {folder}.")
    raise SystemExit

print(f"Loaded {len(documents)} pages")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=settings.chunk_size,
    chunk_overlap=settings.chunk_overlap,
)

chunks = splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks")

embeddings = OllamaEmbeddings(
    model=settings.embed_model,
    base_url=settings.ollama_host
)

db_path = Path(settings.vector_db_dir) / folder.name

# Prompt for overwrite if index already exists
if db_path.exists():
    choice = input(
        f"\nAn index already exists at {db_path}.\n"
        "Do you want to overwrite it (delete existing index)? [y/N]: "
    ).strip().lower()
    
    if choice == 'y':
        print(f"Deleting existing index at {db_path}...")
        try:
            shutil.rmtree(db_path)
        except Exception as e:
            print(f"Error clearing existing index: {e}")
            raise SystemExit
        print("Existing index cleared.")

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
print(f"Saved to: {db_path}")