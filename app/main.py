from fastapi import FastAPI, UploadFile, File, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.schemas.document import DocumentProcessingResponse
from app.services.pdf_service import PDFProcessingEngine

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    return {"status": "healthy", "service": settings.PROJECT_NAME}

@app.post(
    f"{settings.API_V1_STR}/process-pdf",
    response_model=DocumentProcessingResponse,
    status_code=status.HTTP_200_OK
)
async def process_pdf(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"): # type: ignore
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid file format. Uploaded file must be a PDF."
        )

    content = await file.read()
    max_bytes = settings.MAX_FILE_SIZE_MB * 1024 * 1024
    
    if len(content) > max_bytes:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File size exceeds maximum threshold of {settings.MAX_FILE_SIZE_MB}MB."
        )

    try:
        pages_data = PDFProcessingEngine.process_pdf_document(content)
        return DocumentProcessingResponse(
            filename=file.filename, # type: ignore
            total_pages=len(pages_data),
            file_size_bytes=len(content),
            pages=pages_data
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal document processing error: {str(e)}"
        )