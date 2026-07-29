import asyncio

from app.evaluator.evaluation_runner import EvaluationRunner
from app.evaluator.report_generator import ReportGenerator


async def run_evaluation():

    runner = EvaluationRunner()

    results = await runner.run()

    report = ReportGenerator()

    report.generate(results)


if __name__ == "__main__":

    asyncio.run(run_evaluation())