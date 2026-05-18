from fastapi import APIRouter, File, HTTPException, UploadFile, status

from app.services.document_service import DocumentService
from app.models.document_models import DocumentoResponse

router = APIRouter(
    prefix="/api/v1/documents",
    tags=["Documents"]
)

document_service = DocumentService()


@router.post(path="/upload", response_model=DocumentoResponse, status_code=status.HTTP_201_CREATED)
async def index_document(file: UploadFile = File(...)) -> DocumentoResponse:
    is_pdf_content_type = file.content_type == "application/pdf"
    is_pdf_filename = bool(file.filename and file.filename.lower().endswith(".pdf"))

    if not is_pdf_content_type and not is_pdf_filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Apenas arquivos PDF sao aceitos."
        )

    try:
        pdf_bytes = await file.read()
        chunks_created = document_service.process_pdf(
            pdf_bytes=pdf_bytes,
            source=file.filename or "Upload PDF"
        )

        return DocumentoResponse(
            message="Documento PDF indexado com sucesso.",
            chunks_created=chunks_created
        )
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno ao indexar documento."
        )
