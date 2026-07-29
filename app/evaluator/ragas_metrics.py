from ragas import SingleTurnSample
from ragas.metrics import Faithfulness

from app.config.settings import settings


class RagasMetrics:

    def __init__(self):

        self.faithfulness = Faithfulness(
            llm_model=settings.OPENAI_EVAL_MODEL,
        )

    async def evaluate(
        self,
        question: str,
        answer: str,
        context: str,
    ):

        sample = SingleTurnSample(
            user_input=question,
            response=answer,
            retrieved_contexts=[context],
        )

        score = await self.faithfulness.single_turn_ascore(sample)

        return {
            "faithfulness": score
        }