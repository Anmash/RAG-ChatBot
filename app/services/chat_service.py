import time
from pathlib import Path
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langsmith import traceable, get_current_run_tree
from app.config.settings import settings
from app.rag.retriever import HybridRetriever

class ChatService:
    def __init__(self):
        self.retriever = HybridRetriever()
        self.llm = ChatOpenAI(model=settings.OPENAI_MODEL,temperature=0,api_key=settings.OPENAI_API_KEY,)
        self.prompt = ChatPromptTemplate.from_template("""
You are an enterprise knowledge-base assistant.

Answer using only the provided context.
If the context does not contain enough information, say so.
Do not invent missing facts.

Context:
{context}

Question:
{question}

Answer:
""")

    @traceable(name="hybrid_rag_chat",run_type="chain",tags=["hybrid-search", "flashrank", "pdf-rag"],)
    def _run_chat(self, question: str) -> dict:
        run_tree = get_current_run_tree()
        trace_id = str(run_tree.trace_id) if run_tree else None

        # Retrieve hybrid-search candidates and re-rank them
        documents = self.retriever.retrieve(question)

        # Build context from the final ranked chunks
        context = self.retriever.format_context(documents)

        # Generate the answer
        prompt_value = self.prompt.invoke({"context": context,"question": question,})
        llm_response = self.llm.invoke(prompt_value)

        sources = [{"source": Path(doc.metadata.get("source", "Unknown source")).name,
        "page": doc.metadata.get("page"),}for doc in documents]

        return {
            "question": question,
            "answer": llm_response.content,
            "sources": sources,
            "trace_id": trace_id,
            # Internal fields for evaluation; not exposed by the API
            "_context": context,
            "_documents": documents,
            "_usage": getattr(llm_response, "usage_metadata", None),
        }

    def chat(self, question: str) -> dict:
        # Measure end-to-end local execution time
        start = time.perf_counter()
        result = self._run_chat(question)
        elapsed_ms = round((time.perf_counter() - start) * 1000, 2)

        # Keep the customer-facing response small and predictable
        return {
            "question": result["question"],
            "answer": result["answer"],
            "sources": result["sources"],
            "trace_id": result["trace_id"],
            "latency_ms": elapsed_ms,
        }

    def chat_for_evaluation(self, question: str) -> dict:
        # Preserve the context and document content for offline evaluation
        start = time.perf_counter()
        result = self._run_chat(question)
        elapsed_ms = round((time.perf_counter() - start) * 1000, 2)

        return {
            "question": result["question"],
            "answer": result["answer"],
            "context": result["_context"],
            "sources": result["sources"],
            "documents": result["_documents"],
            "trace_id": result["trace_id"],
            "latency_ms": elapsed_ms,
            "usage": result["_usage"],
        }
