import os
from dotenv import load_dotenv
from google import genai

from app.retriever import retrieve

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_answer(question):
    results = retrieve(question)

    if len(results) == 0:
        return "No relevant information found."

    context = "\n\n".join([r["text"] for r in results])

    prompt = f"""
Answer the question ONLY using the context below.

Context:
{context}

Question:
{question}

If the answer is not present in the context, say:
'I could not find relevant information in the documents.'
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text


if __name__ == "__main__":
    question = input("Question: ")

    answer = generate_answer(question)

    print("\nAnswer:\n")
    print(answer)