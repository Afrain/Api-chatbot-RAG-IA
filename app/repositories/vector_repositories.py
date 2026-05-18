from langchain_core.documents import Document

from app.infrastructure.vector_store import VectorStore

class VertoRepository:
    """
    Repositório responsável pelas operações vetoriais.
    """
    def __init__(self) -> None:
        self.vector_store = VectorStore().get_vector_store()
    
    def add_document(self, documentos: list[Document]) -> None:
        self.vector_store.add_documents(documentos)

    def similarity_search(self, query: str, k: int = 3) -> list[Document]:
        return self.vector_store.similarity_search(query, k)
