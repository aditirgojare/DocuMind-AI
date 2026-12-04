
import os
from dotenv import load_dotenv
from groq import Groq

from backend.services.retriever import retrieve_chunks

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_answer(question):

    retrieved_chunks = retrieve_chunks(question)

    if not retrieved_chunks:
        return {
            "answer": "I couldn't find relevant information in the uploaded documents.",
            "sources": []
        }
    
    context = ""

    for chunk in retrieved_chunks:
        context += f"""
        Source: {chunk['source']}
        Page: {chunk['page']}
        Content: {chunk['text']}
        """

    prompt = f"""
    You are an AI document assistant.

    Answer the user's question using only the
    information provided in the context.

    If the answer is not available in the context,
    clearly say that the information is not available
    in the uploaded documents.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    answer = response.choices[0].message.content

    return {
        "answer": answer,
        "sources": retrieved_chunks
    }
