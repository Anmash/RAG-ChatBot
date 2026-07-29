from deepeval.metrics import (
    AnswerRelevancyMetric,
    HallucinationMetric,
    GEval,
)
from deepeval.models import GPTModel
from deepeval.test_case import LLMTestCase
from deepeval.test_case import LLMTestCaseParams

from app.config.settings import settings


class DeepEvalMetrics:

    def __init__(self):

        self.model = GPTModel(
            model=settings.OPENAI_EVAL_MODEL,
            api_key=settings.OPENAI_API_KEY,
        )

    def evaluate(
        self,
        question: str,
        expected_answer: str,
        actual_answer: str,
        context: str,
    ) -> dict:

        test_case = LLMTestCase(
            input=question,
            actual_output=actual_answer,
            expected_output=expected_answer,
            context=[context],
            retrieval_context=[context],
        )

        answer_relevancy = AnswerRelevancyMetric(
            threshold=0.7,
            model=self.model,
            include_reason=True,
        )

        hallucination = HallucinationMetric(
            threshold=0.3,
            model=self.model,
            include_reason=True,
        )

        correctness = GEval(
            name="Correctness",
            criteria="""
            Determine whether the ACTUAL OUTPUT correctly answers
            the INPUT and matches the EXPECTED OUTPUT.
            """,
            evaluation_params=[
                LLMTestCaseParams.INPUT,
                LLMTestCaseParams.ACTUAL_OUTPUT,
                LLMTestCaseParams.EXPECTED_OUTPUT,
            ],
            model=self.model,
        )

        answer_relevancy.measure(test_case)
        hallucination.measure(test_case)
        correctness.measure(test_case)

        return {

            "answer_relevancy": answer_relevancy.score,
            "answer_relevancy_reason": answer_relevancy.reason,

            "hallucination": hallucination.score,
            "hallucination_reason": hallucination.reason,

            "correctness": correctness.score,
            "correctness_reason": correctness.reason,
        }