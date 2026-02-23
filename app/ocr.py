import fitz
import pytesseract
from PIL import Image

def extract_text(file_path):
    if file_path.endswith(".pdf"):
        doc = fitz.open(file_path)
        text = ""
        for page in doc:
            text += page.get_text()
        return text
    else:
        image = Image.open(file_path)
        return pytesseract.image_to_string(image)