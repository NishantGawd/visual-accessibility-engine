from pydantic import BaseModel
from typing import List

class AdvancedPageResult(BaseModel):
    page_number: int
    structured_markdown: str
    contains_math: bool
    contains_figures: bool

class AdvancedDocumentResponse(BaseModel):
    filename: str
    total_pages: int
    pages: List[AdvancedPageResult]