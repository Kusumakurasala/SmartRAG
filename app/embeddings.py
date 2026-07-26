from sentence_transformers import SentenceTransformer
from chunker import chunk_documents
from ingestion import load_documents

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(chunks):
    embeddings = []

    for chunk in chunks:
        vector = model.encode(chunk["text"]).tolist()

        embeddings.append({
            "id": chunk["id"],
            "text": chunk["text"],
            "source": chunk["source"],
            "embedding": vector
        })

    return embeddings


if __name__ == "__main__":
    docs = load_documents("data/raw_documents")

    chunks = chunk_documents(docs)

    vectors = create_embeddings(chunks)

    print(f"\nTotal Embeddings: {len(vectors)}")

    print("-" * 40)
    print("ID:", vectors[0]["id"])
    print("Source:", vectors[0]["source"])
    print("Embedding Dimension:", len(vectors[0]["embedding"]))