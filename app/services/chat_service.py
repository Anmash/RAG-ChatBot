import time

from app.llm.ollama_client import OllamaClient
from app.rag.retriever import Retriever


class ChatService:

    def __init__(self):
        self.llm_client = OllamaClient()
        self.retriever = Retriever()

    def ask(self, question: str) -> dict:
        """
        Process a user question using RAG and return
        all information required for evaluation.
        """

        question = question.strip()

        if not question:
            return {
                "question": question,
                "context": "",
                "answer": "Please enter a question.",
                "latency": 0.0,
            }

        start_time = time.perf_counter()

        context = self.retriever.retrieve(question)

        answer = self.llm_client.generate_response(
            question=question,
            context=context,
        )

        latency = round(time.perf_counter() - start_time, 3)

        return {
            "question": question,
            "context": context,
            "answer": answer,
            "latency": latency,
        }