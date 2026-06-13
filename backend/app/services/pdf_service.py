import fitz
import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import os

# Windows Tesseract path
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text_from_pdf(pdf_path: str):

    """
    Extract text from PDF.
    If no text found -> fallback to OCR.
    """

    doc = fitz.open(pdf_path)

    full_text = ""

    # Try regular extraction first
    for page in doc:
        text = page.get_text()
        full_text += text

    # If text exists -> return
    if len(full_text.strip()) > 100:
        return {
            "text": full_text,
            "method": "direct"
        }

    # Otherwise use OCR
    print("No readable text found. Running OCR...")

    images = convert_from_path(
    pdf_path,
    poppler_path=r"D:\develop\AI-Contract-Agent\poppler\Library\bin"
)

    ocr_text = ""

    for image in images:
        text = pytesseract.image_to_string(image)
        ocr_text += text + "\n"

    return {
        "text": ocr_text,
        "method": "ocr"
    }