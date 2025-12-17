import pdfplumber
import re

def extract_text_from_pdf(pdf_path_or_file):
    """
    Extracts text from a given PDF file path or file-like object.
    """
    text = ""
    try:
        with pdfplumber.open(pdf_path_or_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return None
    return text

def clean_text(text):
    """
    Basic text cleaning: removes extra spaces, newlines, and non-printable characters.
    """
    if not text:
        return ""
    
    # Remove multiple newlines
    text = re.sub(r'\n+', '\n', text)
    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text)
    # Strip leading/trailing whitespace
    text = text.strip()
    return text
