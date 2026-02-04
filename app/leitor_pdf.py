from PyPDF2 import PdfReader

def ler_pdf(caminho_arquivo):
    texto_completo = ""

    try:
        leitor = PdfReader(caminho_arquivo)

        for pagina in leitor.pages:
            texto = pagina.extract_text()
            if texto:
                texto_completo += texto + "\n"


    except Exception as erro:
        print(f"erro ao ler PDF: {erro}")

    return texto_completo
                        