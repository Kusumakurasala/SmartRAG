from fastapi import FastAPI
from app.generator import generate_answer

app = FastAPI(
    title="SmartRAG API",
    version="1.0.0",
    description="Cost-Efficient Retrieval-Augmented Generation API"
)


@app.get("/")
def home():
    return {
        "message": "SmartRAG API is running!"
    }


@app.get("/query")
def query(question: str):
    answer = generate_answer(question)

    return {
        "question": question,
        "answer": answer
    }