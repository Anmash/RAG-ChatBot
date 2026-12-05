from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.config.settings import settings

class TextSplitter:
    def __init__(self):
        chunk_size = settings.CHUNK_SIZE
        chunk_overlap = settings.CHUNK_OVERLAP
        if chunk_size <= 0:
            raise ValueError("CHUNK_SIZE must be greater than zero.")
        if chunk_overlap < 0 or chunk_overlap >= chunk_size:
            raise ValueError("CHUNK_OVERLAP must be non-negative and smaller than CHUNK_SIZE.")
        self.splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size,chunk_overlap=chunk_overlap,
                                                       add_start_index=True,) #Track each chunk's character offset in its source page

    def split_documents(self, documents: list[Document]) -> list[Document]:
        if not documents:
            raise ValueError("No documents provided for splitting.")

        return self.splitter.split_documents(documents)
