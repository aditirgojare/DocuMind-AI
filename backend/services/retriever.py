
from backend.services.embeddings import generate_embeddings
from backend.services.vector_store import collection

def retrieve_chunks(question, k=3):
    print("UPDATED RETRIEVER CODE IS RUNNING")
    question_embedding = generate_embeddings([question])

    results = collection.query(
        query_embeddings=question_embedding.tolist(),
        n_results=k,
        include=["documents", "metadatas", "distances"]
    )

    distance_threshold = 1.25
    print("CURRENT THRESHOLD:", distance_threshold)
    retrieved_chunks = []

    for i in range(len(results["documents"][0])):

        distance = results["distances"][0][i]

        print("Checking distance:", distance)
        print("Threshold:", distance_threshold)

        if distance > distance_threshold:
            print("REJECTED")
            continue

        print("ACCEPTED")

        retrieved_chunks.append({
            "text": results["documents"][0][i],
            "page": results["metadatas"][0][i]["page"],
            "source": results["metadatas"][0][i]["source"],
            "distance": distance
    })