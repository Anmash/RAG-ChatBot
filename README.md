# Enterprise RAG Chatbot with Automated Evaluation

## Overview

This project is an enterprise-style Retrieval-Augmented Generation (RAG) chatbot built using **Ollama**, **LangChain**, and **FAISS**. It retrieves relevant information from enterprise knowledge documents and generates context-aware responses using a local LLM.

The project also includes an automated evaluation framework that measures the quality of generated responses using **DeepEval** and **RAGAS**, producing CSV and Excel evaluation reports.

## Features

- Retrieval-Augmented Generation (RAG)
- Local LLM inference using Ollama
- FAISS vector database for semantic search
- HuggingFace sentence embeddings
- Enterprise folder structure
- Gradio-based chat interface
- Automated LLM evaluation
- CSV and Excel report generation

## Tech Stack

- Python
- LangChain
- Ollama
- FAISS
- HuggingFace Embeddings
- Gradio
- DeepEval
- RAGAS
- Pandas
- OpenPyXL

## Project Structure

rag-chatbot
│
├── app
│   ├── config
│   ├── evaluator
│   ├── llm
│   ├── prompts
│   ├── rag
│   ├── services
│   ├── ui
│   └── utils
│
├── datasets
├── knowledge
├── reports
├── vector_store
├── requirements.txt
└── main.py

## Workflow

1. Load enterprise knowledge documents.
2. Split documents into chunks.
3. Generate embeddings using HuggingFace.
4. Store embeddings in a FAISS vector database.
5. Retrieve the most relevant chunks for a user query.
6. Send the retrieved context and user question to Ollama.
7. Generate a context-aware response.
8. Evaluate the generated response using DeepEval and RAGAS.
9. Export evaluation results to CSV and Excel reports.

## Evaluation Metrics

### DeepEval

- Answer Relevancy
- Correctness
- Hallucination

### RAGAS

- Faithfulness
- Answer Relevancy
- Context Precision
- Context Recall

### Additional Metrics

- Response Latency

## Running the Project

### Build the Vector Store

python -m app.rag.build_vector_store

### Start the Chatbot

python -m app.ui.gradio_app

### Run Automated Evaluation

python main.py

## Sample Knowledge Base

- Leave Policy
- Health Insurance
- Public Holidays

## Output

The evaluation framework generates:

- reports/evaluation_report.csv
- reports/evaluation_report.xlsx

Each report includes:

- Question
- Expected Answer
- Generated Answer
- Retrieved Context
- DeepEval Metrics
- RAGAS Metrics
- Response Latency

## Future Enhancements

- Hybrid Search (BM25 + Vector Search)
- Cross-Encoder Reranking
- FastAPI REST API
- LangGraph Agent Workflow
- Conversation Memory
- Docker Support
- CI/CD Evaluation Pipeline

## Author

Aakash Singh