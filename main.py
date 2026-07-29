import asyncio

from app.evaluator.evaluate import run_evaluation


def main():
    asyncio.run(run_evaluation())


if __name__ == "__main__":
    main()