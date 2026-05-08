import os

from fastapi import APIRouter, UploadFile, File

from app.services.document_service import DocumentService

router = APIRouter()

UPLOAD_DIR = "uploads"

@router.post("/extract/{doc_type}")
async def extract_document(
    doc_type: str,
    file: UploadFile = File(...)
):

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(file_path, "wb") as f:
        f.write(await file.read())

    result = DocumentService.process_document(
        file_path
    )

    return result
