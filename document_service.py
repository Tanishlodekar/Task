from app.ocr.ocr_engine import OCREngine
from app.extraction.aadhaar_extractor import AadhaarExtractor

from app.database.db import SessionLocal
from app.database.models import Document

class DocumentService:

    @staticmethod
    def process_document(path):

        text = OCREngine.extract_text(path)

        data = AadhaarExtractor.extract(text)

        db = SessionLocal()

        new_doc = Document(

            aadhaar_number=data["aadhaar_number"],

            name=data["name"],

            dob=data["dob"],

            gender=data["gender"],

            address=data["address"]
        )

        db.add(new_doc)

        db.commit()

        db.close()

        return data
