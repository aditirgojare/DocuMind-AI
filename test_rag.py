
from backend.services.rag_pipeline import generate_answer

question = "What is software testing?"

result = generate_answer(question)

print("\nANSWER:")
print(result["answer"])

print("\nSOURCES:")

for source in result["sources"]:
    print("Document:", source["source"])
    print("Page:", source["page"])
