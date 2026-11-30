from backend.services.document_processor import extract_text_from_pdf

pdf_path = "documents/sample.pdf"

pages = extract_text_from_pdf(pdf_path)

for page in pages:
    print("Page:", page["page"])
    print(page["text"])
    print("-" * 50)