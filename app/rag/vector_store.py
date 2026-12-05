from langchain_chroma import Chroma
from app.config.settings import BASE_DIR
from app.rag.embedding_model import EmbeddingModel

class VectorStore:
    def __init__(self):
        self.embedding_model = EmbeddingModel().get_embeddings()
        self.vector_store_path = BASE_DIR / "chroma_db"
        self.vector_store_path.mkdir(parents=True, exist_ok=True)
        self.collection_name = "rag_documents"

    def create_vector_store(self, chunks):
        if not chunks:
            raise ValueError("No document chunks provided for indexing.")

        return Chroma.from_documents(documents=chunks,embedding=self.embedding_model,
            collection_name=self.collection_name,persist_directory=str(self.vector_store_path),
            collection_metadata={"hnsw:space": "cosine"},)

    def load_vector_store(self, chunks=None):
        vector_store = Chroma(collection_name=self.collection_name,embedding_function=self.embedding_model,
            persist_directory=str(self.vector_store_path),create_collection_if_not_exists=False,)

        if vector_store._collection.count() == 0:
            if chunks is not None:
                return self.create_vector_store(chunks)

            raise FileNotFoundError(f"Chroma collection '{self.collection_name}' is empty or has not been created.")

        return vector_store
