from app.rag.document_loader import DocumentLoader
from app.rag.text_splitter import TextSplitter
from app.rag.vector_store import VectorStore


class Retriever:

    def __init__(self):

        self.document_loader = DocumentLoader()
        self.text_splitter = TextSplitter()
        self.vector_store = VectorStore()

        documents = self.document_loader.load_documents()

        chunks = self.text_splitter.split_documents(documents)

        self.db = self.vector_store.load_vector_store(chunks)

    def retrieve(
        self,
        query: str,
        k: int = 3,
    ) -> str:
        """
        Retrieve the most relevant document chunks.
        """

        documents = self.db.similarity_search(
            query=query,
            k=k,
        )

        context = "\n\n".join(
            document.page_content
            for document in documents
        )

        return context