import os
from PyPDF2 import PdfReader

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

def read_documents():
    texts = []

    for file in os.listdir(DATA_DIR):
        path = os.path.join(DATA_DIR, file)

        if file.endswith(".pdf"):
            reader = PdfReader(path)
            text = " ".join(
                page.extract_text()
                for page in reader.pages
                if page.extract_text()
            )
            texts.append(text)

        elif file.endswith(".txt"):
            with open(path, "r", encoding="utf-8") as f:
                texts.append(f.read())

    return texts
