from langchain_openai import OpenAIEmbeddings
from app.config.settings import settings

class EmbeddingModel:
    def __init__(self):
        if not settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is missing from application settings.")
        self.model_name = settings.EMBEDDING_MODEL
        self.embeddings = OpenAIEmbeddings(model=self.model_name,api_key=settings.OPENAI_API_KEY,)

    def get_embeddings(self):
        return self.embeddings