from fastapi import FastAPI, UploadFile, File
import os
from leitor_pdf import ler_pdf
from leitor_docx import ler_docx

app = FastAPI(title="Document Reader API")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PASTA_ENTRADA = os.path.join(BASE_DIR, "..", "data", "entrada")
PASTA_SAIDA = os.path.join(BASE_DIR, "..", "data", "saida")

os.makedirs(PASTA_ENTRADA, exist_ok=True)
os.makedirs(PASTA_SAIDA, exist_ok=True)

@app.post("/upload")
async def upload_arquivo(file: UploadFile = File(...)):
    caminho_arquivo = os.path.join(PASTA_ENTRADA, file.filename)

    with open(caminho_arquivo, "wb") as f:
        f.write(await file.read())

    if file.filename.lower().endswith(".pdf"):
        texto = ler_pdf(caminho_arquivo)
    elif file.filename.lower().endswith(".docx"):
        texto = ler_docx(caminho_arquivo)
    else:
        return {"erro": "Formato não suportado"}

    nome_saida = file.filename.rsplit(".", 1)[0] + ".txt"
    caminho_saida = os.path.join(PASTA_SAIDA, nome_saida)

    with open(caminho_saida, "w", encoding="utf-8") as f:
        f.write(texto)

    return {
        "mensagem": "Arquivo processado com sucesso",
        "arquivo_saida": nome_saida
    }

