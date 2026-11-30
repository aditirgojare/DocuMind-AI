import chromadb

client = chromadb.PersistentClient(path="vectorstore")

collection = client.get_or_create_collection(
    name="document_knowledge"
)


def store_chunks(chunks, embeddings, document_name):

    ids = []
    documents = []
    metadata = []

    for i, chunk in enumerate(chunks):
        ids.append(f"{document_name}_{i}")
        documents.append(chunk["text"])

        metadata.append({
            "page": chunk["page"],
            "source": document_name
        })

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings.tolist(),
        metadatas=metadata
    )

    print(f"{len(chunks)} chunks stored successfully!")