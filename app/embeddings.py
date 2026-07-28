from sentence_transformers import SentenceTransformer

from app.chunker import chunk_documents
from app.ingestion import load_documents

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(chunks):
    vectors = []

    for chunk in chunks:
        embedding = model.encode(chunk["text"]).tolist()

        vectors.append({
            "id": chunk["id"],
            "text": chunk["text"],
            "embedding": embedding,
            "source": chunk["source"]
        })

    return vectors


if __name__ == "__main__":
    docs = load_documents("data/raw_documents")

    chunks = chunk_documents(docs)

    vectors = create_embeddings(chunks)

    print(f"Created Embeddings: {len(vectors)}")