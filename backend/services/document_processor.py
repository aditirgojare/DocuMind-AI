import pymupdf

def extract_text_from_pdf(pdf_file):

    doc = pymupdf.open(pdf_file)

    extracted_data = []

    for page_number, page in enumerate(doc, start=1):

        text = page.get_text()

        if text.strip():
            extracted_data.append({
                "page": page_number,
                "text": text
            })

    doc.close()

    return extracted_data