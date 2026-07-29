from app.evaluator.deepeval_metrics import DeepEvalMetrics
# from app.evaluator.ragas_metrics import RagasMetrics


class Metrics:

    def __init__(self):

        self.deepeval = DeepEvalMetrics()
        # self.ragas = RagasMetrics()

    async def evaluate(
        self,
        question: str,
        expected_answer: str,
        actual_answer: str,
        context: str,
    ):

        deepeval_result = self.deepeval.evaluate(
            question=question,
            expected_answer=expected_answer,
            actual_answer=actual_answer,
            context=context,
        )

        # ragas_result = await self.ragas.evaluate(
        #     question=question,
        #     answer=actual_answer,
        #     context=context,
        # )

        return {
            **deepeval_result,
            # **ragas_result,
        }