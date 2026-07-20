import fitz  # PyMuPDF
from io import BytesIO
from PIL import Image
from typing import List
from app.config import settings
from app.schemas.document import PageExtractionResult
from app.services.ocr_service import perform_ocr

class PDFProcessingEngine:
    @staticmethod
    def process_pdf_document(pdf_bytes: bytes) -> List[PageExtractionResult]:
        """
        Parses PDF bytes, extracts native text streams page-by-page,
        and triggers Tesseract OCR fallback if native text is absent.
        """
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        results = []

        for page_num in range(len(doc)):
            page = doc[page_num]
            rect = page.rect
            raw_text = page.get_text("text").strip() # type: ignore
            
            ocr_used = False
            final_text = raw_text

            # Trigger OCR fallback if extracted text is negligible (scanned image or vector path)
            if len(raw_text) < 20:
                pix = page.get_pixmap(dpi=settings.DEFAULT_RENDER_DPI) # type: ignore
                img = Image.open(BytesIO(pix.tobytes("png")))
                final_text = perform_ocr(img)
                ocr_used = True

            results.append(
                PageExtractionResult(
                    page_number=page_num + 1,
                    width=rect.width,
                    height=rect.height,
                    text_character_count=len(final_text),
                    extracted_text=final_text,
                    ocr_fallback_used=ocr_used
                )
            )

        doc.close()
        return results