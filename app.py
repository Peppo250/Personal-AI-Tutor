from pathlib import Path

import streamlit as st

from langchain_chroma import Chroma
from langchain_ollama import (
    ChatOllama,
    OllamaEmbeddings,
)

from config import *

st.set_page_config(
    page_title="Personal AI Tutor",
    layout="wide"
)

st.title("📚 Personal AI Tutor")

knowledge_dir = Path("knowledge")

subjects = [
    f.name
    for f in knowledge_dir.iterdir()
    if f.is_dir()
]

if not subjects:
    st.error(
        "No subjects found inside knowledge/"
    )
    st.stop()

subject = st.sidebar.selectbox(
    "Subject",
    subjects
)

db_path = Path(VECTOR_DB_DIR) / subject

if not db_path.exists():
    st.warning(
        f"No index found for {subject}.\n"
        f"Run build_index.py first."
    )
    st.stop()

embeddings = OllamaEmbeddings(
    model=EMBED_MODEL
)

vectordb = Chroma(
    persist_directory=str(db_path),
    embedding_function=embeddings
)

retriever = vectordb.as_retriever(
    search_kwargs={"k": TOP_K}
)

question = st.text_area(
    "Ask a question"
)

if st.button("Ask"):

    if not question.strip():
        st.stop()

    docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    if len(context) < MIN_CONTEXT_LENGTH:

        st.error(
            "Insufficient evidence found "
            "in selected materials."
        )
        st.stop()

    prompt = f"""
You are an educational tutor.

IMPORTANT RULES:

1. Answer ONLY using the provided context.
2. Never use outside knowledge.
3. If answer is not contained in context, reply:

I do not have sufficient information in the selected materials.

4. Cite sources.

CONTEXT:

{context}

QUESTION:

{question}
"""

    llm = ChatOllama(
        model=LLM_MODEL,
        temperature=0
    )

    response = llm.invoke(prompt)

    st.subheader("Answer")
    st.write(response.content)

    st.subheader("Sources")

    shown = set()

    for doc in docs:

        source = doc.metadata.get(
            "source_file",
            "Unknown"
        )

        page = doc.metadata.get(
            "page",
            "?"
        )

        key = f"{source}-{page}"

        if key in shown:
            continue

        shown.add(key)

        st.markdown(
            f"- **{source}** "
            f"(Page {page})"
        )