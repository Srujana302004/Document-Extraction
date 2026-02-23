from fastapi import FastAPI, UploadFile
import shutil
import os

from ocr import extract_text
from classifier import classify_document
from extractor import extract_invoice, extract_packing_list, extract_table_from_pdf
from exporter import export_json, export_excel

app = FastAPI()

@app.post("/process")
async def process_document(file: UploadFile):
    
    file_path = f"temp_{file.filename}"
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(file_path)
    doc_type = classify_document(text)

    if doc_type == "Invoice":
        data = extract_invoice(text)
    elif doc_type == "Packing List":
        data = extract_packing_list(text)
    else:
        return {"error": "Unknown document type"}

    # Extract table if PDF
    if file_path.endswith(".pdf"):
        data["Line Items"] = extract_table_from_pdf(file_path)

    filename = file.filename.split(".")[0]
    export_json(data, filename)
    export_excel(data, filename)

    os.remove(file_path)

    return data