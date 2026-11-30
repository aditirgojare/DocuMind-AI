from backend.services.document_processor import extract_text_from_pdf
from backend.services.chunking import create_chunks

pages = extract_text_from_pdf("documents/sample.pdf")

chunks = create_chunks(pages)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print("\nChunk:", i)
    print("Page:", chunk["page"])
    print(chunk["text"])