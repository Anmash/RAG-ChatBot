import json

from app.config.settings import BASE_DIR, settings


class DatasetLoader:
    """
    Loads evaluation test cases from a JSONL file.
    """

    def __init__(self):
        self.dataset_path = BASE_DIR / settings.DATASET_PATH

    def load(self) -> list[dict]:
        """
        Returns:
            [
                {
                    "question": "...",
                    "expected_answer": "..."
                }
            ]
        """

        dataset = []

        with open(self.dataset_path, "r", encoding="utf-8") as file:

            for line in file:

                line = line.strip()

                if not line:
                    continue

                dataset.append(json.loads(line))

        return dataset