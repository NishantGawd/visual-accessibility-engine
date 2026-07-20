from pydantic import BaseModel
from typing import List

class PageExtractionResult(BaseModel):
    page_number: int
    width: float
    height: float
    text_character_count: int
    extracted_text: str
    ocr_fallback_used: bool

class DocumentProcessingResponse(BaseModel):
    filename: str
    total_pages: int
    file_size_bytes: int
    pages: List[PageExtractionResult]