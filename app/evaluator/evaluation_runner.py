from app.services.chat_service import ChatService
from app.evaluator.dataset_loader import DatasetLoader
from app.evaluator.metrics import Metrics


class EvaluationRunner:

    def __init__(self):
        self.dataset_loader = DatasetLoader()
        self.chat_service = ChatService()
        self.metrics = Metrics()

    async def run(self):

        dataset = self.dataset_loader.load()

        results = []

        for row in dataset:

            question = row["question"]
            expected_answer = row["expected_answer"]

            response = self.chat_service.ask(question)

            evaluation = await self.metrics.evaluate(
                question=question,
                expected_answer=expected_answer,
                actual_answer=response["answer"],
                context=response["context"],
            )

            results.append(
                {
                    "question": question,
                    "expected_answer": expected_answer,
                    "actual_answer": response["answer"],
                    "context": response["context"],
                    "latency": response["latency"],
                    **evaluation,
                }
            )

        return results