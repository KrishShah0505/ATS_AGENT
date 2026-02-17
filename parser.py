import pdfplumber
from docx import Document
import io

def parse_resume(filename, content):

    if filename.endswith(".pdf"):

        text = ""
        with pdfplumber.open(io.BytesIO(content)) as pdf:
            for page in pdf.pages:
                text += page.extract_text()

        return {"raw_text": text}

    elif filename.endswith(".docx"):

        doc = Document(io.BytesIO(content))
        text = "\n".join([p.text for p in doc.paragraphs])

        return {"raw_text": text}

    return {"raw_text": ""}
