import fitz  # PyMuPDF
import docx

def extract_text(filepath):
    if filepath.endswith('.pdf'):
        doc = fitz.open(filepath)
        text = "".join([page.get_text() for page in doc])
        return text
    elif filepath.endswith('.docx'):
        doc = docx.Document(filepath)
        return "\n".join([p.text for p in doc.paragraphs])
    return ""
