import pdfplumber
                
def extract_text_from_pdf(path: str) -> str:
    texto = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            texto += page.extract_text() or ""
    return texto


