from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

from app.config.settings import get_settings

class VectorStore:
    """
    Responsável pela conexão com o banco vetorial.
    """
    def __init__(self) -> None:
        
        settings = get_settings()

        self.embeddings = OpenAIEmbeddings(
            api_key=settings.openai_api_key
        )

        self.vector_store = Chroma(
            persist_directory=settings.vector_db_path,
            embedding_function=self.embeddings
        )

    def get_vector_store(self) -> Chroma:
        return self.vector_store