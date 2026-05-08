import re

class AadhaarExtractor:

    @staticmethod
    def extract(text):

        aadhaar = re.findall(
            r"\d{4}\s?\d{4}\s?\d{4}",
            text
        )

        dob = re.findall(
            r"\d{2}/\d{2}/\d{4}",
            text
        )

        gender = "Male"

        if "Female" in text:
            gender = "Female"

        lines = text.split("\n")

        cleaned_lines = [
            line.strip()
            for line in lines
            if line.strip()
        ]

        name = cleaned_lines[1] if len(cleaned_lines) > 1 else "Not Found"

        address = " ".join(cleaned_lines[4:8])

        return {

            "aadhaar_number":
            aadhaar[0] if aadhaar else "Not Found",

            "name":
            name,

            "dob":
            dob[0] if dob else "Not Found",

            "gender":
            gender,

            "address":
            address
        }
