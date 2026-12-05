from flashrank import Ranker 
from langchain_classic.retrievers import (EnsembleRetriever,ContextualCompressionRetriever)
from langchain_community.retrievers import BM25Retriever
from langsmith import traceable
from app.config.settings import settings
from app.rag.document_loader import DocumentLoader
from app.rag.text_splitter import TextSplitter
from app.rag.vector_store import VectorStore
from langchain_community.document_compressors import FlashrankRerank

class HybridRetriever:
    def __init__(self):
        self.document_loader = DocumentLoader()
        self.text_splitter = TextSplitter()
        self.vector_store = VectorStore()
        documents = self.document_loader.load_documents()
        self.chunks = self.text_splitter.split_documents(documents)
        if not self.chunks:
            raise ValueError("No document chunks available for retrieval.")
        self.db = self.vector_store.load_vector_store(self.chunks)
        self.vector_retriever = self.db.as_retriever(search_type="similarity",search_kwargs={"k": settings.RETRIEVAL_TOP_K},)
        self.bm25_retriever = BM25Retriever.from_documents(self.chunks)
        self.bm25_retriever.k = settings.RETRIEVAL_TOP_K
        self.hybrid_retriever = EnsembleRetriever(retrievers=[self.bm25_retriever,self.vector_retriever,],
                                           weights=[0.5, 0.5],)
        self.reranker = FlashrankRerank(top_n=settings.RETRIEVAL_TOP_K,)
        self.retriever = ContextualCompressionRetriever(base_retriever=self.hybrid_retriever,base_compressor=self.reranker,)

    @traceable(name="hybrid_retrieval", run_type="retriever")
    def retrieve(self, query: str) -> list:
        return self.retriever.invoke(query)

    @staticmethod
    def format_context(documents: list) -> str:
        sections = []

        for index, doc in enumerate(documents, start=1):
            source = doc.metadata.get("source", "Unknown source")
            page = doc.metadata.get("page", "Unknown page")
            sections.append(f"[Chunk {index} | Source: {source} | Page: {page}]\n {doc.page_content}")
        return "\n\n".join(sections)
