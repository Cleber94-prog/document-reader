import cv2
import numpy as np

def preprocess_image(image_path):
    # 1️⃣ Ler imagem
    image = cv2.imread(image_path)

    # 2️⃣ Converter para escala de cinza
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 3️⃣ Aumentar contraste (CLAHE - profissional)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    contrast = clahe.apply(gray)

    # 4️⃣ Remover ruído
    denoised = cv2.fastNlMeansDenoising(contrast, None, 30, 7, 21)

    # 5️⃣ Binarização (fundamental para OCR)
    _, thresh = cv2.threshold(
        denoised,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    return thresh
