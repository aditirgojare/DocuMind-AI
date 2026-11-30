from backend.services.document_processor import extract_text_from_pdf
from backend.services.chunking import create_chunks
from backend.services.embeddings import generate_embeddings
from backend.services.vector_store import store_chunks

pdf_path = "documents/sample.pdf"

pages = extract_text_from_pdf(pdf_path)

chunks = create_chunks(pages)

texts = [chunk["text"] for chunk in chunks]

embeddings = generate_embeddings(texts)

store_chunks(chunks, embeddings, "sample.pdf")