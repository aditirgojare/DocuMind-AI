from langchain_text_splitters import RecursiveCharacterTextSplitter

def create_chunks(pages):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = []

    for page in pages:

        page_chunks = text_splitter.split_text(page["text"])

        for chunk in page_chunks:

            clean_text = chunk.replace("_", "").strip()

            if len(clean_text) > 30:
                chunks.append({
                    "page": page["page"],
                    "text": clean_text
                })

    return chunks