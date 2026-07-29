from langchain_huggingface import HuggingFaceEmbeddings


class EmbeddingModel:
    """
    Singleton wrapper for embedding model.
    """

    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True},
        )

    def get_embeddings(self):
        return self.embeddings