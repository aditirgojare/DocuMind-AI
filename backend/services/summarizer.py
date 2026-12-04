from backend.services.document_processor import extract_text_from_pdf
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq()

def split_text(text, chunk_size=3000):

    chunks = []

    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])

    return chunks

def summarize_pdf(pdf_file, summary_type="Short"):

    extracted_data = extract_text_from_pdf(pdf_file)

    full_text = ""

    for page in extracted_data:
        full_text += page["text"] + "\n"

    chunks = split_text(full_text)

    if summary_type == "Short":
        summary_instruction = "Create a brief summary."

    elif summary_type == "Detailed":
        summary_instruction = "Create a detailed summary covering all important information."

    elif summary_type == "Bullet Points":
        summary_instruction = "Summarize the content using clear bullet points."

    else:
        summary_instruction = "Create a clear and simple summary."
           
    chunk_summaries = []

    for chunk in chunks:

        prompt = f"""
        Summarize the following text in simple and clear language.
        Include only the important points.

        Text:
        {chunk}

        Summary:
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

        chunk_summary = response.choices[0].message.content

        chunk_summaries.append(chunk_summary)

    combined_text = "\n".join(chunk_summaries)

    final_prompt = f"""
    Create the final summary in this format: {summary_type}.

    {summary_instruction}

    Remove repeated information and include all important points.

    Summaries:
    {combined_text}

    Final Summary:
    """

    final_response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": final_prompt
            }
        ],
        temperature=0.2
    )

    return final_response.choices[0].message.content