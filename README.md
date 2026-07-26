# SmartRAG

A Cost-Efficient Retrieval-Augmented Generation (RAG) application built using Python, ChromaDB, Sentence Transformers, Gemini API, and FastAPI.

## Features

- PDF, HTML and Markdown document ingestion
- Automatic document chunking
- Semantic embeddings using all-MiniLM-L6-v2
- ChromaDB vector storage
- Semantic search
- Gemini-powered answer generation
- FastAPI REST API
- Swagger documentation

## Tech Stack

- Python 3.14
- FastAPI
- ChromaDB
- Sentence Transformers
- Google Gemini API
- PyMuPDF
- BeautifulSoup

## Project Structure

```
SmartRAG/
│
├── app/
├── chroma_db/
├── data/
├── diagrams/
├── evaluation/
├── reports/
├── screenshots/
├── README.md
├── .env
└── requirements.txt
```

## Installation

```bash
git clone <repository-url>

cd SmartRAG

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

## Run

```bash
python app/ingestion.py

python app/chunker.py

python app/embeddings.py

python app/vector_store.py

uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

## Example Query

```
What is Retrieval-Augmented Generation?
```

## Vector Store

ChromaDB

## Embedding Model

all-MiniLM-L6-v2

## Generator Model

Gemini 2.5 Flash

## Author

Kusumanjali Kurasala