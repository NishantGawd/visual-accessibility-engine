import pytesseract
from PIL import Image

def perform_ocr(image: Image.Image) -> str:
    """Fallback OCR pipeline using Tesseract engine for scanned or low-text PDF pages."""
    try:
        text = pytesseract.image_to_string(image, lang="eng")
        return text.strip()
    except Exception as e:
        return f"[OCR Extraction Error: {str(e)}]"