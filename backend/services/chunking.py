from langchain_text_splitters import RecursiveCharacterTextSplitter

def create_chunks(pages):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = []

    for page in pages:

        sections = page["text"].split("\n\n")

        for section in sections:

            section = section.strip()

            if len(section) < 30:
                continue

            section_chunks = text_splitter.split_text(section)

            for chunk in section_chunks:

                clean_text = chunk.replace("_", "").strip()

                if len(clean_text) > 30:

                    chunks.append({
                        "page": page["page"],
                        "text": clean_text
                    })

    return chunks