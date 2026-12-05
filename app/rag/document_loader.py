from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from app.config.settings import BASE_DIR, settings

class DocumentLoader:
    def __init__(self):
        self.knowledge_path = BASE_DIR / settings.KNOWLEDGE_PATH

    def load_documents(self):
        if not self.knowledge_path.is_dir():
            raise FileNotFoundError(f"Knowledge directory not found: {self.knowledge_path}")

        loader = DirectoryLoader(path=str(self.knowledge_path),glob="*.pdf",loader_cls=PyPDFLoader,
                                 silent_errors=False,)

        documents = loader.load()

        if not documents:
            raise ValueError(f"No PDF pages loaded from: {self.knowledge_path}")
        return documents
