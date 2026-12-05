from app.rag.document_loader import DocumentLoader
from app.rag.text_splitter import TextSplitter
from app.rag.vector_store import VectorStore

class VectorStoreBuilder:
    def __init__(self):
        self.loader = DocumentLoader()
        self.splitter = TextSplitter()
        self.vector_store = VectorStore()

    def build(self):
        try:
            vector_store = self.vector_store.load_vector_store()
            print("Chroma vector store already exists.")
            return vector_store

        except FileNotFoundError:
            pass

        documents = self.loader.load_documents()
        print(f"Loaded {len(documents)} document pages.")
        
        chunks = self.splitter.split_documents(documents)
        print(f"Generated {len(chunks)} chunks.")

        vector_store = self.vector_store.create_vector_store(chunks)
        print("Chroma vector store is ready.")

        return vector_store
