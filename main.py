import os
from fastapi import FastAPI, UploadFile, File
from app.pdf_utils import extract_text_from_pdf
from app.text_cleaner import clean_text
from app.chunking import chunk_text
from app.ai_engine import generate_insights


app = FastAPI()

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():

    return {
        "message": "AI Document Insight Extractor Running"
    }


@app.post("/upload-pdf/")
async def upload_pdf(file: UploadFile = File(...)):

    #PDF
    if not file.filename.lower().endswith(".pdf"):

        return {
            "error": "Only PDF files are allowed"
        }

    # File size validation
    MAX_FILE_SIZE = 10 * 1024 * 1024

    contents = await file.read()

    if len(contents) > MAX_FILE_SIZE:

        return {
            "error": "File size exceeds 10 MB limit"
        }

    # Save uploaded file
    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as buffer:

        buffer.write(contents)

    raw_text = extract_text_from_pdf(file_path)

    cleaned_text = clean_text(raw_text)

    # Chunk text
    chunks = chunk_text(cleaned_text)

    # Use first chunks for AI
    combined_text = " ".join(chunks[:3])

    # Generate AI insights
    ai_response = generate_insights(combined_text)

    return {
        "filename": file.filename,
        "total_chunks": len(chunks),
        "ai_analysis": ai_response
    }
#streamlit run frontend/streamlit_app.py
#uvicorn app.main:app --reload
#venv\Scripts\activate