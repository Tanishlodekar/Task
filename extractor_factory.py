from app.extraction.aadhaar_extractor import AadhaarExtractor

class ExtractorFactory:

    @staticmethod
    def get_extractor(document_type):

        extractors = {
            "aadhaar": AadhaarExtractor()
        }

        return extractors.get(document_type)
