from pathlib import Path

from app.config.settings import BASE_DIR, settings


class DocumentLoader:

    def __init__(self):
        self.knowledge_path = BASE_DIR / settings.KNOWLEDGE_PATH

    def load_documents(self) -> list[dict]:
        """
        Load all .txt documents from the knowledge folder.
        """

        documents = []

        for file_path in self.knowledge_path.glob("*.txt"):

            content = file_path.read_text(encoding="utf-8").strip()

            documents.append(
                {
                    "source": file_path.name,
                    "content": content,
                }
            )

        return documents