import sys
from pathlib import Path
import streamlit as st

# Setup sys.path to resolve src directory correctly from project root
sys.path.append(str(Path(__file__).resolve().parents[2]))

from src.tutor.core import TutorRAG
from src.tutor.config import settings

st.set_page_config(
    page_title="Personal AI Tutor",
    layout="wide"
)

st.title("📚 Personal AI Tutor")

# Cache the RAG pipeline instance
@st.cache_resource
def get_tutor():
    return TutorRAG()

tutor = get_tutor()

# Check if Ollama is running
if not tutor.is_ollama_online():
    st.error(
        f"Cannot connect to Ollama at '{settings.ollama_host}'. "
        "Please ensure Ollama is running and accessible."
    )
    st.info("You can download Ollama from https://ollama.com and run it locally.")
    st.stop()

knowledge_dir = Path("data/knowledge")

subjects = [
    f.name
    for f in knowledge_dir.iterdir()
    if f.is_dir()
]

if not subjects:
    st.error(
        "No subjects found inside data/knowledge/"
    )
    st.stop()

subject = st.sidebar.selectbox(
    "Subject",
    subjects
)

db_path = Path(settings.vector_db_dir) / subject

if not db_path.exists():
    st.warning(
        f"No index found for {subject}.\n"
        f"Run scripts/build_index.py first."
    )
    st.stop()

question = st.text_area(
    "Ask a question"
)

if st.button("Ask"):

    if not question.strip():
        st.stop()

    with st.spinner("Thinking..."):
        result = tutor.ask(subject, question)

    st.subheader("Answer")
    st.write(result["answer"])

    if result["sources"]:
        st.subheader("Sources")
        for source in result["sources"]:
            st.markdown(
                f"- **{source['source']}** "
                f"(Page {source['page']})"
            )