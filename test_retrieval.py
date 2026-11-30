from backend.services.retriever import retrieve_chunks

question = "What is software testing?"

results = retrieve_chunks(question)

for result in results:

    print("\nPage:", result["page"])
    print("Source:", result["source"])
    print("Text:", result["text"])