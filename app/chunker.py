from langchain_text_splitters import RecursiveCharacterTextSplitter
from ingestion import load_documents


def chunk_documents(documents, chunk_size=500, chunk_overlap=50):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = []

    for doc in documents:
        texts = splitter.split_text(doc["text"])

        for i, text in enumerate(texts):
            chunks.append({
                "id": f"{doc['file_name']}_{i}",
                "text": text,
                "source": doc["file_name"]
            })

    return chunks


if __name__ == "__main__":
    docs = load_documents("data/raw_documents")

    chunks = chunk_documents(docs)

    print(f"\nTotal Chunks: {len(chunks)}")

    for chunk in chunks:
        print("-" * 40)
        print(chunk["id"])
        print(chunk["text"])


if __name__ == "__main__":
    from ingestion import load_documents

    docs = load_documents("data/raw_documents")

    chunks = chunk_documents(docs)

    print("Total Chunks:", len(chunks))

    for chunk in chunks:
        print("-" * 40)
        print(chunk["id"])
        print(chunk["text"])