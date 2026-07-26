import chromadb
from chromadb.config import Settings

from ingestion import load_documents
from chunker import chunk_documents
from embeddings import create_embeddings

# Create / Open Chroma database
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="smart_rag_collection"
)


def store_embeddings(vectors):
    ids = []
    documents = []
    embeddings = []
    metadatas = []

    for item in vectors:
        ids.append(item["id"])
        documents.append(item["text"])
        embeddings.append(item["embedding"])
        metadatas.append({
            "source": item["source"]
        })

    # Remove duplicates (idempotent re-ingest)
    existing = collection.get(ids=ids)

    existing_ids = set(existing["ids"])

    new_ids = []
    new_docs = []
    new_embeddings = []
    new_metadata = []

    for i, doc_id in enumerate(ids):
        if doc_id not in existing_ids:
            new_ids.append(ids[i])
            new_docs.append(documents[i])
            new_embeddings.append(embeddings[i])
            new_metadata.append(metadatas[i])

    if len(new_ids) > 0:
        collection.add(
            ids=new_ids,
            documents=new_docs,
            embeddings=new_embeddings,
            metadatas=new_metadata
        )

    print("Total vectors in database:", collection.count())


if __name__ == "__main__":
    docs = load_documents("data/raw_documents")

    chunks = chunk_documents(docs)

    vectors = create_embeddings(chunks)

    store_embeddings(vectors)