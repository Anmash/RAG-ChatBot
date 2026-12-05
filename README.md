# Enterprise RAG Chatbot with Automated Evaluation

An enterprise-style Retrieval-Augmented Generation (RAG) application that retrieves relevant information from internal knowledge documents and generates context-aware answers using Large Language Models (LLMs).

The project combines document ingestion, text processing, embedding generation, vector-based retrieval, LLM-powered response generation, and automated RAG evaluation.

It also provides an evaluation pipeline using DeepEval and RAGAS to measure retrieval and response quality.

## Key Features

- **Document Ingestion:** Load enterprise knowledge documents.
- **Document Processing:** Split documents into smaller chunks for efficient retrieval.
- **Embedding Generation:** Generate semantic embeddings using Hugging Face models.
- **Vector Search:** Store and retrieve document embeddings.
- **RAG Pipeline:** Retrieve relevant context and generate grounded answers.
- **Local LLM Support:** Run models locally using Ollama.
- **Chat Interface:** Interact with the RAG application through Gradio.
- **Automated Evaluation:** Evaluate RAG responses using DeepEval and RAGAS.
- **Evaluation Reports:** Export evaluation results into CSV and Excel formats.
- **Observability:** LangSmith dependency is available for LLM tracing and debugging where configured.

## Architecture

```text
                 Enterprise Knowledge Base
                            |
                            v
                    Document Loader
                            |
                            v
                     Text Splitter
                            |
                            v
                   Embedding Model
                            |
                            v
                     Vector Store
                            |
                            |
User Query ----------------+
    |
    v
Retriever
    |
    v
Relevant Document Chunks
    |
    v
Prompt Construction
    |
    v
Local LLM (Ollama)
    |
    v
Generated Response
    |
    v
Gradio Chat Interface
```

### RAG Evaluation Pipeline

```text
             Evaluation Dataset
                     |
                     v
                Test Questions
                     |
                     v
                 RAG Pipeline
                     |
                     v
             Generated Responses
                     |
          +----------+----------+
          |                     |
          v                     v
       DeepEval                RAGAS
          |                     |
          +----------+----------+
                     |
                     v
              Evaluation Results
                     |
                     v
              CSV / Excel Reports
```

## Technology Stack

| Category | Technologies |
|---|---|
| Language | Python |
| LLM Framework | LangChain |
| Local LLM | Ollama |
| Embeddings | Hugging Face Sentence Transformers |
| Vector Database | ChromaDB / FAISS (depending on configured implementation) |
| Retrieval | Semantic Search, BM25 |
| UI | Gradio |
| Evaluation | DeepEval, RAGAS |
| Observability | LangSmith |
| Data Processing | Pandas, OpenPyXL |
| Configuration | Pydantic, Python Dotenv |

## Project Structure

```text
RAG-ChatBot/
│
├── app/
│   ├── config/
│   ├── evaluator/
│   ├── llm/
│   ├── prompts/
│   ├── rag/
│   ├── services/
│   ├── ui/
│   └── utils/
│
├── chroma_db/
│
├── datasets/
│
├── knowledge/
│
├── tests/
│
├── .gitignore
├── requirements.txt
└── README.md
```

### Directory Responsibilities

| Directory | Responsibility |
|---|---|
| `app/config/` | Application settings and configuration |
| `app/evaluator/` | RAG evaluation components |
| `app/llm/` | LLM initialization and integrations |
| `app/prompts/` | Prompt templates |
| `app/rag/` | Document ingestion, retrieval, and RAG pipeline |
| `app/services/` | Application-level services |
| `app/ui/` | Gradio chatbot interface |
| `app/utils/` | Shared utilities and helper functions |
| `chroma_db/` | Persistent Chroma vector database, where used |
| `datasets/` | Evaluation datasets |
| `knowledge/` | Enterprise knowledge documents |
| `tests/` | Automated tests |

## RAG Workflow

### 1. Document Ingestion

Load enterprise knowledge documents from the knowledge directory.

### 2. Text Splitting

Split documents into smaller chunks to improve retrieval accuracy and keep the retrieved context within the LLM context window.

### 3. Embedding Generation

Convert document chunks into vector representations using Hugging Face sentence embedding models.

### 4. Vector Storage

Persist embeddings in the configured vector store for semantic similarity search.

### 5. Retrieval

Retrieve relevant document chunks based on the user's query.

Retrieval can also incorporate techniques such as:

- Maximum Marginal Relevance (MMR)
- Multi-query retrieval
- Hybrid retrieval (BM25 + semantic search)
- Contextual compression

### 6. Response Generation

Pass the retrieved context and user query to the LLM through a structured prompt.

The LLM generates a context-aware response grounded in the retrieved documents.

## RAG Evaluation

The project includes an automated evaluation framework using DeepEval and RAGAS.

### DeepEval Metrics

- Answer Relevancy
- Correctness
- Hallucination

### RAGAS Metrics

- Faithfulness
- Answer Relevancy
- Context Precision
- Context Recall

### Additional Measurements

- Response Latency

### Evaluation Reports

Evaluation results can be exported into:

```text
reports/
├── evaluation_report.csv
└── evaluation_report.xlsx
```

Reports can contain:

- User Question
- Expected Answer
- Generated Answer
- Retrieved Context
- DeepEval Metrics
- RAGAS Metrics
- Response Latency

## Installation and Setup

### Prerequisites

- Python 3.11 or later (use a version compatible with the installed dependencies).
- Ollama installed locally.
- Git.

### 1. Clone the Repository

```bash
git clone https://github.com/Anmash/RAG-ChatBot.git

cd RAG-ChatBot
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Configure Ollama

Install Ollama and download the LLM configured in the application settings.

```bash
ollama pull phi3:mini
```

Start Ollama:

```bash
ollama serve
```

Make sure the model configured in the application matches the downloaded model.

### 5. Environment Configuration

Create a `.env` file in the project root if required by the application.

Example optional LangSmith configuration:

```env
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_PROJECT=enterprise-rag-chatbot
```

Keep API keys and secrets out of source control.

## Running the Application

### Build the Vector Store

```bash
python -m app.rag.build_vector_store
```

### Start the Chatbot

```bash
python -m app.ui.gradio_app
```

### Run Automated Evaluation

```bash
python main.py
```

Run the commands corresponding to the modules available in your checked-out project version.

## Sample Knowledge Base

The application can be used with enterprise knowledge documents such as:

- Leave Policy
- Health Insurance
- Public Holidays

Additional organizational documents can be added to the knowledge directory.

## Future Enhancements

- Advanced Hybrid Search (BM25 + Vector Search)
- Cross-Encoder Reranking
- Advanced Retrieval Strategies
- FastAPI REST API
- Conversation History and Memory
- Docker-based Deployment
- CI/CD-based Automated Evaluation
- Improved RAG Observability and Tracing
- Production-grade Evaluation Datasets

## Learning Objectives

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation
- Document ingestion and preprocessing
- Semantic search and vector databases
- LangChain-based RAG development
- Local LLM integration
- Retrieval optimization
- LLM evaluation and benchmarking
- RAG observability

## Author

**Aakash Singh**

GitHub: https://github.com/Anmash/RAG-ChatBot
