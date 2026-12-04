import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import streamlit as st

import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.services.document_processor import extract_text_from_pdf
from backend.services.chunking import create_chunks
from backend.services.embeddings import generate_embeddings
from backend.services.vector_store import store_chunks, clear_collection
from backend.services.rag_pipeline import generate_answer
from backend.services.summarizer import summarize_pdf
from backend.services.retriever import retrieve_chunks

# Page configuration
st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide"
)

os.makedirs("documents", exist_ok=True)


# Application header
st.title("📚 DocuMind AI")
st.caption("Your AI-powered Enterprise Knowledge Assistant")

st.divider()


# Sidebar - Document Management
st.sidebar.title("📁 Document Management")
st.sidebar.write("Upload your documents to get started.")

uploaded_files = st.sidebar.file_uploader(
    "Upload your PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:

    st.sidebar.write("Selected files:", len(uploaded_files))

    if st.sidebar.button("⚙️ Process PDFs", use_container_width=True):

        with st.spinner("Processing documents..."):

            clear_collection()

            successful_files = 0

            for uploaded_file in uploaded_files:

                try:
                    file_path = os.path.join(
                        "documents",
                        os.path.basename(uploaded_file.name)
                    )

                    with open(file_path, "wb") as file:
                        file.write(uploaded_file.getvalue())

                    pages = extract_text_from_pdf(file_path)

                    if not pages:
                        st.sidebar.warning(
                            f"No readable text found in {uploaded_file.name}"
                        )
                        continue

                    chunks = create_chunks(pages)

                    if not chunks:
                        st.sidebar.warning(
                            f"No valid chunks found in {uploaded_file.name}"
                        )
                        continue

                    embeddings = generate_embeddings(
                        [chunk["text"] for chunk in chunks]
                    )

                    store_chunks(
                        chunks,
                        embeddings,
                        uploaded_file.name
                    )

                    successful_files += 1

                except Exception as e:
                    st.sidebar.error(
                        f"Error processing {uploaded_file.name}: {e}"
                    )

            if successful_files > 0:
                st.sidebar.success(
                    f"{successful_files} PDF(s) processed successfully!"
                )
            else:
                st.sidebar.warning("No PDFs were processed successfully.")


st.sidebar.divider()


# Clear Chat
if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("🗑️ Clear Chat", use_container_width=True):
    st.session_state.messages = []
    st.rerun()


# Main application tabs
chat_tab, summary_tab = st.tabs([
    "💬 Chat with Documents",
    "📄 Text Summarization"
])


# Chat with Documents
with chat_tab:

    st.subheader("Ask Your Documents")
    st.write(
        "Ask questions about your uploaded PDFs and get "
        "context-based answers with source references."
    )

    st.divider()

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message["role"] == "assistant" and message.get("sources"):
                with st.expander("📚 Sources used"):

                    unique_sources = {}

                    for source in message["sources"]:
                        filename = source["source"]

                        if filename not in unique_sources:
                            unique_sources[filename] = source

                    for i, (filename, source) in enumerate(
                        unique_sources.items(), start=1
                    ):
                        st.markdown(f"**Source {i} — {filename}**")

                        pages = sorted({
                            s["page"]
                            for s in message["sources"]
                            if s["source"] == filename
                        })

                        st.caption(f"Pages: {', '.join(map(str, pages))}")

                        st.markdown(
                            f"**Source {i} — {source['source']}**"
                        )

                        st.caption(f"Page {source['page']}")
                        st.info(source["text"])
                        st.divider()

    question = st.chat_input(
        "Ask a question about your documents..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Searching documents and generating answer..."):

                try:
                    result = generate_answer(question)

                    answer = result["answer"]
                    sources = result["sources"]

                    st.markdown(answer)

                    with st.expander("📚 Sources used"):

                        unique_sources = {}

                        for source in sources:
                            filename = source["source"]

                            if filename not in unique_sources:
                                unique_sources[filename] = source

                        for i, (filename, source) in enumerate(
                            unique_sources.items(), start=1
                        ):
                            st.markdown(f"**Source {i} — {filename}**")

                            pages = sorted({
                                s["page"]
                                for s in sources
                                if s["source"] == filename
                            })

                            st.caption(f"Pages: {', '.join(map(str, pages))}")

                            st.markdown(
                                f"**Source {i} — {source['source']}**"
                            )

                            st.caption(f"Page {source['page']}")
                            st.info(source["text"])
                            st.divider()

                except Exception:
                    answer = (
                        "Sorry, something went wrong while generating "
                        "your answer. Please try again."
                    )
                    sources = []
                    st.error(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "sources": sources
        })


# Text Summarization
with summary_tab:

    st.subheader("PDF Text Summarization")

    st.write(
        "Generate simple and meaningful summaries from your uploaded PDF documents."
    )

    st.divider()

    pdf_files = [
        file for file in os.listdir("documents")
        if file.lower().endswith(".pdf")
    ]

    if pdf_files:

        selected_pdf = st.selectbox(
            "📄 Select a PDF to summarize",
            pdf_files
        )

        if st.button("✨ Generate Summary", use_container_width=True):

            file_path = os.path.join("documents", selected_pdf)

            with st.spinner("Analyzing document and generating summary..."):

                try:
                    summary = summarize_pdf(file_path)

                    st.success("Summary generated successfully!")

                    st.markdown("### 📝 Document Summary")
                    st.write(summary)

                except Exception as e:
                    st.error(f"Error generating summary: {e}")

    else:
        st.info("Please upload and process a PDF from the sidebar first.")