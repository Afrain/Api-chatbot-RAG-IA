from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """
    Configurações globais da aplicação.

    Valores são carregados automaticamente do arquivo .env
    """

    app_name: str = "Chatbot Atendimento Api"
    app_version: str = "1.0.0"
    app_env: str = "development"

    openai_api_key: str
    openai_model: str = "gpt-4o-mini"

    vector_db_path: str = "./data/chroma"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

@lru_cache
def get_settings() -> Settings:
    """
    Retorna uma instância cacheada das configurações.

    Isso evita
    """
    return Settings()