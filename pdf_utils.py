import fitz
import pytesseract
from pdf2image import convert_from_path
import re


def clean_text(text):
    """
    Clean extracted medical text.
    """

    text = re.sub(r'\s+', ' ', text)

    text = re.sub(r'\n+', '\n', text)

    return text.strip()


def extract_text_from_pdf(pdf_path):
    """
    Extract text from PDF using:
    1. Direct text extraction
    2. OCR fallback for scanned pages
    """

    full_text = []

    try:
        pdf_document = fitz.open(pdf_path)

        total_pages = len(pdf_document)

        print(f"Total Pages Found: {total_pages}")

        for page_number in range(total_pages):

            print(f"Processing Page {page_number + 1}...")

            try:
                page = pdf_document[page_number]

                # Try normal text extraction
                text = page.get_text()

                # If page has very little text -> use OCR
                if not text or len(text.strip()) < 50:

                    print(f"OCR applied on Page {page_number + 1}")

                    images = convert_from_path(
                        pdf_path,
                        first_page=page_number + 1,
                        last_page=page_number + 1
                    )

                    ocr_text = ""

                    for image in images:
                        ocr_text += pytesseract.image_to_string(image)

                    text = ocr_text

                text = clean_text(text)

                full_text.append(
                    f"\n\n--- PAGE {page_number + 1} ---\n{text}"
                )

            except Exception as page_error:

                full_text.append(
                    f"\n\n--- PAGE {page_number + 1} ERROR ---\n{str(page_error)}"
                )

        pdf_document.close()

        final_text = "\n".join(full_text)

        return final_text.strip()

    except Exception as e:

        return f"PDF EXTRACTION ERROR: {str(e)}"