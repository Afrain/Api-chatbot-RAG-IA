from pydantic import BaseModel, Field

class DocumentRequest(BaseModel):
    content: str = Field(
        min_length=10,
        description="Texto que será indexado no banco de dados vetorial"
    )

class DocumentoResponse(BaseModel):
    message: str
    chunks_created: int
