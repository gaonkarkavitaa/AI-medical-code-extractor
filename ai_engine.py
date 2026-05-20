import os

import google.generativeai as genai

from dotenv import load_dotenv

from app.prompts import MEDICAL_RECORD_ANALYSIS_PROMPT


# Load environment variables
load_dotenv()


# Configure Gemini API
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)


# Load model
model = genai.GenerativeModel(
    "gemini-2.5-flash-lite"
)


def generate_insights(document_text):

    try:

        prompt = MEDICAL_RECORD_ANALYSIS_PROMPT.format(
            document_text=document_text
        )

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        return f"AI ERROR: {str(e)}"