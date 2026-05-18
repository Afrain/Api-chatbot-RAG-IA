from fastapi import FastAPI

from app.config.settings import get_settings
from app.controllers.chat_controller import router as chat_router
from app.controllers.document_controller import router as document_router
from app.controllers.web_controller import router as web_router

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="API para chatboot com RAG usando FastAPI, LangChain e OpenAi."
)

app.include_router(chat_router)
app.include_router(document_router)
app.include_router(web_router)

@app.get(path="/health")
def helt_check() -> dict[str, str]:
    """
    Endpoint para testar se a api está rodando.
    """
    return {
        "status" : "OK",
        "app" : settings.app_name,
        "version" : settings.app_version,
        "environment" : settings.app_env
    }
