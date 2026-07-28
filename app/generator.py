import os
import time

from dotenv import load_dotenv
from groq import Groq

from app.retriever import retrieve

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_answer(question):
    start_time = time.time()

    results = retrieve(question)

    print(f"Retrieved chunks: {len(results)}")

    if len(results) == 0:
        return "No relevant information found."

    context = "\n\n".join([r["text"] for r in results])

    prompt = f"""
Answer the question ONLY using the context below.

Context:
{context}

Question:
{question}

If the answer is not present in the context, reply exactly:

I could not find relevant information in the documents.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    end_time = time.time()

    print(f"Latency: {end_time - start_time:.2f} seconds")

    answer = response.choices[0].message.content

    if hasattr(response, "usage") and response.usage:
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Completion tokens: {response.usage.completion_tokens}")
        print(f"Total tokens: {response.usage.total_tokens}")

    return answer


if __name__ == "__main__":
    question = input("Question: ")

    answer = generate_answer(question)

    print("\nAnswer:\n")
    print(answer)