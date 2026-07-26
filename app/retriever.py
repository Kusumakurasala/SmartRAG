import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Open Chroma database
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_collection("smart_rag_collection")


def retrieve(query, top_k=5):
    query_embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    retrieved = []

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    for doc, meta in zip(documents, metadatas):
        retrieved.append({
            "text": doc,
            "source": meta.get("source", "Unknown")
        })

    return retrieved


if __name__ == "__main__":
    question = input("Enter your question: ")

    chunks = retrieve(question)

    print("\nRetrieved Chunks:\n")

    for i, chunk in enumerate(chunks):
        print("-" * 50)
        print(f"Rank {i+1}")
        print(chunk["text"])