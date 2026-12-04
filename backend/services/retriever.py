from backend.services.embeddings import generate_embeddings
from backend.services.vector_store import collection

def retrieve_chunks(question, k=10):
    question_embedding = generate_embeddings([question])

    all_docs = collection.get(include=["metadatas"])

    stored_sources = set(
        item["source"] for item in all_docs["metadatas"]
    )

    results = collection.query(
        query_embeddings=question_embedding.tolist(),
        n_results=k,
        include=["documents", "metadatas", "distances"]
    )

    distance_threshold = 1.25
    retrieved_chunks = []

    for i in range(len(results["documents"][0])):

        distance = results["distances"][0][i]


        if distance > distance_threshold:
            continue


        retrieved_chunks.append({
            "text": results["documents"][0][i],
            "page": results["metadatas"][0][i]["page"],
            "source": results["metadatas"][0][i]["source"],
            "distance": distance
        })

    return retrieved_chunks