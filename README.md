Document Reader API

API desenvolvida em Python com FastAPI para leitura e extração de texto de arquivos PDF, com suporte a OCR.

----Tecnologias utilizadas

Python 3

FastAPI

Uvicorn

pdfplumber

PyMuPDF (fitz)

Tesseract OCR

Pydantic

----Funcionalidades

Upload de arquivos PDF

Extração de texto de PDFs pesquisáveis

Suporte a OCR para PDFs escaneados

Documentação automática com Swagger (/docs)

Estrutura organizada em camadas (app, services)

----Como executar o projeto
1️. Criar ambiente virtual
python -m venv venv

2️. Ativar ambiente virtual

Windows:

venv\Scripts\activate

3️. Instalar dependências
pip install -r requirements.txt

4️. Executar servidor
uvicorn app.main:app --reload

5️. Acessar documentação

Abra no navegador:

http://127.0.0.1:8000/docs

----Estrutura do Projeto
document-reader/
│
├── app/
│   └── main.py
│
├── services/
│   └── pdf_reader.py
│
├── requirements.txt
└── README.md

----Autor

Desenvolvido por Cleber de Oliveira
Estudante de Engenharia da Computação
Com experiência em desenvolvimento web, backend e APIs REST.