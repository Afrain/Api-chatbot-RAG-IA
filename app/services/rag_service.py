from app.infrastructure.vector_store import VectorStore

class RagService:
    """
    Serviço responsável por recuperar contexto relevante do banco vetorial.
    """

    def __init__(self) -> None:
        self.vector_store = VectorStore().get_vector_store()
    
    def context_search(self, question: str, k: int = 3) -> str:

        documents_with_score = self.vector_store.similarity_search_with_score(query=question, k=k)
        documents = [doc for doc, score in documents_with_score if score < 0.45]

        if not documents:
            return ""
        
        context = "\n\n".join(document.page_content for document in documents)

        return context
