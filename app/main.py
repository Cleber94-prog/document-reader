from fastapi import FastAPI, UploadFile, File
import shutil
import os

from .services.pdf_reader import extract_text_from_pdf
from app.services.ocr_reader import extract_text_from_image

app = FastAPI(title="Document Reader API")

os.makedirs("uploads", exist_ok=True)

@app.post("/upload/pdf")
async def upload_pdf(file: UploadFile = File(...)):
    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text_from_pdf(file_path)

    return {
        "arquivo": file.filename,
        "preview_texto": text[:500]
    }

@app.post("/upload/image")
async def upload_image(file: UploadFile = File(...)):
    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text_from_image(file_path)

    return {
        "arquivo": file.filename,
        "preview_texto": text[:500]
    }

    



