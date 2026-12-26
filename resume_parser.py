
from PyPDF2 import PdfReader

def extract_resume_text(pdf_file):

    try:
        reader = PdfReader(pdf_file)

        # Check password protection
        if reader.is_encrypted:
            try:
                reader.decrypt("")
            except Exception:
                return "Error reading resume: Password-protected PDF."

        resume_text = ""

        # Extract text from each page
        for page in reader.pages:
            text = page.extract_text()

            if text:
                resume_text += text + "\n"

        # Check whether PDF contains readable text
        if not resume_text.strip():
            return "Error reading resume: No readable text found in this PDF."

        return resume_text

    except Exception:
        return "Error reading resume: Invalid, corrupted, or unsupported PDF file."
