from io import BytesIO

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from pypdf import PdfReader

from app.infrastructure.vector_store import VectorStore


class DocumentService:
    """
    Servico responsavel pelo processamento de documentos.
    """

    def __init__(self) -> None:
        self.vector_store = VectorStore().get_vector_store()

    def process_text(self, text: str, source: str = "Insercao manual") -> int:
        if not text.strip():
            raise ValueError("Texto vazio nao pode ser indexado.")

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

        chunks = splitter.split_text(text)

        documents = [
            Document(page_content=chunk, metadata={"source": source})
            for chunk in chunks
        ]

        self.vector_store.add_documents(documents)

        return len(documents)

    def process_pdf(self, pdf_bytes: bytes, source: str = "Upload PDF") -> int:
        if not pdf_bytes:
            raise ValueError("Arquivo PDF vazio.")

        reader = PdfReader(BytesIO(pdf_bytes))
        text = "\n\n".join(
            page.extract_text() or ""
            for page in reader.pages
        ).strip()

        if not text:
            raise ValueError("PDF sem texto extraivel.")

        return self.process_text(text=text, source=source)
