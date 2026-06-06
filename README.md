# AI Career Assistant

AI Career Assistant is a Streamlit-based application that helps IT professionals tailor resumes, generate cover letters, prepare job applications, track applications, and practice interviews.

## Features

- Resume upload and parsing
- AI resume analysis
- AI cover letter generation
- Job application package generation
- Job match scoring
- Interview question generation
- Interview answer feedback
- Saved application tracking
- SQLite database storage

## Tech Stack

- Python
- Streamlit
- OpenAI API
- SQLite
- pdfplumber
- python-docx

## Run Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py --server.port 8502