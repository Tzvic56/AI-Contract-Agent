from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import shutil
from uuid import uuid4

from app.services.pdf_service import extract_text_from_pdf
from app.services.vector_service import store_document

router = APIRouter()

UPLOAD_DIR = "uploads/raw"


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    # Validate PDF
    if not file.filename.endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    # Generate unique filename
    unique_id = str(uuid4())
    filename = f"{unique_id}_{file.filename}"

    file_path = os.path.join(UPLOAD_DIR, filename)

    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text
    extraction_result = extract_text_from_pdf(file_path)

    text = extraction_result["text"]
    method = extraction_result["method"]

    # Store in vector DB
    indexing_result = store_document(
        text=text,
        metadata={
            "source": filename
        }
    )

    return {
        "message": "PDF uploaded and processed",
        "filename": filename,
        "extraction_method": method,
        "chunks_created": indexing_result["chunks_created"],
        "text_preview": text[:1000]
    }