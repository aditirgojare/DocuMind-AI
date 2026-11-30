from backend.services.embeddings import generate_embeddings

texts = [
    "Employees are entitled to 20 days of annual leave.",
    "Employees can take twenty days of vacation every year.",
    "Python is a programming language."
]

embeddings = generate_embeddings(texts)

print("Number of texts:", len(texts))
print("Embedding shape:", embeddings.shape)

print("\nFirst text embedding:")
print(embeddings[0])

print("\nFirst 5 values:")
print(embeddings[0][:5])