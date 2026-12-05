from unittest.mock import MagicMock, patch
from langchain_core.documents import Document
from app.rag.retriever import HybridRetriever

def test_retrieve_returns_documents():
    # Create a sample retrieved document
    expected_docs = [
        Document(page_content="BlueOrbit Systems offers APIGateway.",metadata={"source": "Details.pdf", "page": 0},)
    ]

    # Avoid initializing the real vector store or reranker
    with patch.object(HybridRetriever, "__init__", return_value=None):
        retriever = HybridRetriever()
        retriever.retriever = MagicMock()
        retriever.retriever.invoke.return_value = expected_docs
        result = retriever.retrieve("Which company offers APIGateway?")

    assert len(result) == 1
    assert "BlueOrbit Systems" in result[0].page_content
    assert result[0].metadata["source"] == "Details.pdf"

def test_format_context_includes_source_metadata():
    docs = [
        Document(page_content="BlueOrbit Systems offers APIGateway.",metadata={"source": "Details.pdf", "page": 0},)
    ]

    context = HybridRetriever.format_context(docs)
    assert "BlueOrbit Systems offers APIGateway." in context
    assert "Details.pdf" in context
    assert "Page: 0" in context
