import fitz  # PyMuPDF
from io import BytesIO
from PIL import Image
from typing import List
from app.config import settings
from app.schemas.document import AdvancedPageResult
from app.services.vision_service import VisionAccessibilityEngine

class AdvancedPDFProcessingEngine:
    @staticmethod
    def process_document_visually(pdf_bytes: bytes) -> List[AdvancedPageResult]:
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        results = []

        for page_num in range(len(doc)):
            page = doc[page_num]
            
            # Render page to high-res image for the vision model
            pix = page.get_pixmap(dpi=settings.DEFAULT_RENDER_DPI)
            img = Image.open(BytesIO(pix.tobytes("png")))
            
            # Extract structured layout, math, and chart descriptions via Gemini
            structured_content = VisionAccessibilityEngine.extract_accessible_layout(img)
            
            # Determine flags for the mobile app to trigger specific audio engines
            has_math = "$" in structured_content
            has_figures = "[Figure Description:" in structured_content

            results.append(
                AdvancedPageResult(
                    page_number=page_num + 1,
                    structured_markdown=structured_content,
                    contains_math=has_math,
                    contains_figures=has_figures
                )
            )

        doc.close()
        return results