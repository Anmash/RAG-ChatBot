from langchain_text_splitters import RecursiveCharacterTextSplitter


class TextSplitter:

    def __init__(
        self,
        chunk_size: int = 500,
        chunk_overlap: int = 100,
    ):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

    def split_documents(self, documents: list[dict]) -> list[dict]:
        """
        Split loaded documents into chunks.
        """

        chunks = []

        for document in documents:

            split_text = self.splitter.split_text(
                document["content"]
            )

            for index, chunk in enumerate(split_text):

                chunks.append(
                    {
                        "source": document["source"],
                        "chunk_id": index,
                        "content": chunk,
                    }
                )

        return chunks