
import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.services.document_processor import extract_text_from_pdf
from backend.services.chunking import create_chunks
from backend.services.embeddings import generate_embeddings
from backend.services.vector_store import store_chunks
from backend.services.rag_pipeline import generate_answer

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 DocuMind AI")
st.caption("Your AI-powered Enterprise Knowledge Assistant")

st.divider()

st.sidebar.title("Document Management")

uploaded_files = st.sidebar.file_uploader(
    "Upload your PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:

    st.sidebar.write("Selected files:", len(uploaded_files))

    if st.sidebar.button("Process PDFs"):

        with st.spinner("Processing documents..."):

            os.makedirs("documents", exist_ok=True)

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

st.subheader("Ask your documents")

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask a question about your documents...")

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

                st.markdown(answer)

                with st.expander("📚 Sources used"):
                    for i, source in enumerate(result["sources"], start=1):

                        st.markdown(f"**Source {i} — {source['source']}**")

                        st.caption(f"Page {source['page']}")

                        st.info(source["text"])

                        st.divider()

            except Exception:
                answer = "Sorry, something went wrong while generating your answer. Please try again."
                st.error(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
