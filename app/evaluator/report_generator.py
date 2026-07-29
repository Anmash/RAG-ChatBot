from pathlib import Path

import pandas as pd

from app.config.settings import settings


class ReportGenerator:

    def __init__(self):

        self.report_dir = Path(settings.REPORT_PATH)

        self.report_dir.mkdir(parents=True, exist_ok=True)

    def generate(self, results: list):

        df = pd.DataFrame(results)

        csv_file = self.report_dir / "evaluation_report.csv"
        excel_file = self.report_dir / "evaluation_report.xlsx"

        df.to_csv(csv_file, index=False)

        df.to_excel(excel_file, index=False)

        print(f"\nCSV Report   : {csv_file}")
        print(f"Excel Report : {excel_file}")

        self.print_summary(df)

    def print_summary(self, df):

        print("\n================ Evaluation Summary ================\n")

        print(f"Total Test Cases : {len(df)}")

        if "answer_relevancy" in df.columns:
            print(
                f"Average Answer Relevancy : {df['answer_relevancy'].mean():.3f}"
            )

        if "hallucination" in df.columns:
            print(
                f"Average Hallucination    : {df['hallucination'].mean():.3f}"
            )

        if "correctness" in df.columns:
            print(
                f"Average Correctness      : {df['correctness'].mean():.3f}"
            )

        if "faithfulness" in df.columns:
            print(
                f"Average Faithfulness     : {df['faithfulness'].mean():.3f}"
            )

        if "latency" in df.columns:
            print(
                f"Average Latency (sec)    : {df['latency'].mean():.3f}"
            )

        print("\n====================================================")