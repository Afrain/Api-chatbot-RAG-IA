from fastapi import APIRouter, HTTPException, status
from app.config.settings import get_settings
from app.models.chat_models import ChatRequest, ChatResponse
from app.services.chat_service import ChatSercice

settings = get_settings()
service = ChatSercice()

router = APIRouter(
    prefix="/api/v1/chat",
    tags=["Chat"]
)

@router.post(path="/perguntar", response_model = ChatResponse, status_code=status.HTTP_200_OK)
def chat(request: ChatRequest) -> ChatResponse:
    try:
        response = service.ask(question=request.answer)

        return ChatResponse(response=response)
    
    except Exception as error:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao processar pergunta: {str(error)}"
        )
