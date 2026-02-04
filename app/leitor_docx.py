from docx import Document

def ler_docx(caminho_arquivo):
    texto_completo = ""

    try:
        documento = Document(caminho_arquivo)

        for paragrafo in documento.paragraphs:
            texto_completo += paragrafo.text + "\n"


    except Exception as erro:
       print(f"Erro ao ler DOCX: {erro}")

    return texto_completo


