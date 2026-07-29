from app.rag.document_loader import DocumentLoader
from app.rag.text_splitter import TextSplitter
from app.rag.vector_store import VectorStore


class VectorStoreBuilder:
    """
    Builds the FAISS vector store from the knowledge base.
    """

    def __init__(self):
        self.loader = DocumentLoader()
        self.splitter = TextSplitter()
        self.vector_store = VectorStore()

    def build(self):
        """
        Build and save the vector store.
        """

        documents = self.loader.load_documents()

        chunks = self.splitter.split_documents(documents)

        self.vector_store.create_vector_store(chunks)

        print(f"Indexed {len(documents)} documents.")
        print(f"Created {len(chunks)} chunks.")
        print("FAISS vector store created successfully.")