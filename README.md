# SmartRAG

## Overview

SmartRAG is a Cost-Efficient Retrieval-Augmented Generation (RAG) application built using FastAPI, ChromaDB, Sentence Transformers, and Groq LLM.

## Features

- PDF, HTML and Markdown document support
- ChromaDB vector database
- FastAPI REST API
- Semantic search
- Groq LLM answer generation
- Retrieval evaluation
- Answer evaluation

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
uvicorn app.api:app --reload
```

Open:

http://127.0.0.1:8000/docs

## API Endpoints

GET /

GET /query

## Evaluation

Retrieval Metrics

- Recall@5
- Hit Rate
- MRR
- nDCG@5
- Context Precision

Answer Metrics

- Faithfulness
- Answer Relevance

## Cost Comparison

ChromaDB is a lightweight embedded vector database that avoids the cost of always-on managed vector database services, making it suitable for cost-efficient RAG applications.

## Discussion

ChromaDB was selected because it is free, lightweight, and easy to run locally.

Managed vector databases become preferable for large-scale production deployments requiring high availability and scalability.

The retrieval component is the most important factor affecting answer quality in this project.