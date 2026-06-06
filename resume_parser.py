import pdfplumber
from docx import Document


def extract_text_from_pdf(file):
    text = ""

    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            extracted = page.extract_text()

            if extracted:
                text += extracted + "\n"

    return text


def extract_text_from_docx(file):
    doc = Document(file)

    text = "\n".join([paragraph.text for paragraph in doc.paragraphs])

    return text


def extract_resume_text(uploaded_file):

    if uploaded_file.name.endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)

    elif uploaded_file.name.endswith(".docx"):
        return extract_text_from_docx(uploaded_file)

    elif uploaded_file.name.endswith(".txt"):
        return uploaded_file.read().decode("utf-8")

    else:
        return "Unsupported file type."