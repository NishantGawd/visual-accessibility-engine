import google.generativeai as genai
from PIL import Image
from app.config import settings

# Initialize Gemini Client
genai.configure(api_key=settings.GEMINI_API_KEY)

# Gemini 1.5 Flash is heavily optimized for multi-modal document processing
model = genai.GenerativeModel('gemini-1.5-flash')

class VisionAccessibilityEngine:
    @staticmethod
    def extract_accessible_layout(image: Image.Image) -> str:
        """
        Passes the rasterized page image to Gemini to extract semantic layout, 
        LaTeX math, and contextual figure descriptions.
        """
        prompt = """
        You are an advanced accessibility layout parser for visually impaired students.
        Analyze this document page and extract the entire content into semantic Markdown format.
        
        CRITICAL RULES:
        1. Reading Order: Read the document exactly how a human would (e.g., follow multi-column layouts correctly).
        2. Math & Formulas: Convert all mathematical formulas, fractions, and equations into strict LaTeX format (wrap inline math in $ and block math in $$).
        3. Charts & Figures: Do NOT skip visual data. If you detect a chart, graph, diagram, or image, insert a block formatted exactly like this:
           [Figure Description: Provide a highly detailed, data-rich explanation of what the visual shows, including axes, trends, or key takeaways.]
        4. Tables: Convert all tables into clean Markdown tables.
        5. Noise: Ignore arbitrary page numbers or repeating headers/footers if they interrupt the reading flow.
        
        Output ONLY the structured Markdown.
        """
        
        try:
            response = model.generate_content([prompt, image])
            return response.text.strip()
        except Exception as e:
            return f"[Vision Parsing Error: {str(e)}]"