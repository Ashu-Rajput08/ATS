import fitz
from docx import Document
from io import BytesIO

def extract_text(data, filename):
    if filename.lower().endswith('.pdf'):
        with fitz.open(stream=data, filetype='pdf') as doc:
            text = '\n'.join(page.get_text() for page in doc)
    elif filename.lower().endswith('.docx'):
        doc = Document(BytesIO(data))
        text = '\n'.join([p.text for p in doc.paragraphs] + [c.text for t in doc.tables for r in t.rows for c in r.cells])
    else:
        raise ValueError('Unsupported file format.')
    if not text.strip():
        raise ValueError('No readable text found. Use a text-based PDF or DOCX; scanned PDFs are not supported.')
    return text
