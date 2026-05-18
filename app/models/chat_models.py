from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    answer: str = Field(
        min_length=3,
        description="Pergunta enviada pelo usuário"
    )

class ChatResponse(BaseModel):
    response: str