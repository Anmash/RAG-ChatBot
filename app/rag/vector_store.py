from pathlib import Path

from langchain_community.vectorstores import FAISS

from app.config.settings import BASE_DIR
from app.rag.embedding_model import EmbeddingModel


class VectorStore:

    def __init__(self):
        self.embedding_model = EmbeddingModel().get_embeddings()
        self.vector_store_path = BASE_DIR / "vector_store"

        self.vector_store_path.mkdir(parents=True, exist_ok=True)

    def create_vector_store(self, chunks: list[dict]) -> FAISS:
        """
        Create and persist the FAISS vector store.
        """

        texts = [chunk["content"] for chunk in chunks]

        metadatas = [
            {
                "source": chunk["source"],
                "chunk_id": chunk["chunk_id"],
            }
            for chunk in chunks
        ]

        vector_store = FAISS.from_texts(
            texts=texts,
            embedding=self.embedding_model,
            metadatas=metadatas,
        )

        vector_store.save_local(str(self.vector_store_path))

        return vector_store

    def load_vector_store(
        self,
        chunks: list[dict] | None = None,
    ) -> FAISS:
        """
        Load an existing FAISS vector store.

        If the vector store does not exist, create it using
        the provided chunks.
        """

        index_file = self.vector_store_path / "index.faiss"

        if not index_file.exists():

            if chunks is None:
                raise FileNotFoundError(
                    "Vector store not found and no chunks were provided "
                    "to create a new one."
                )

            print("Creating FAISS vector store...")

            return self.create_vector_store(chunks)

        print("Loading existing FAISS vector store...")

        return FAISS.load_local(
            str(self.vector_store_path),
            self.embedding_model,
            allow_dangerous_deserialization=True,
        )