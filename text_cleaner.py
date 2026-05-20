import re


def remove_duplicate_lines(text):

    lines = text.splitlines()

    unique_lines = []

    seen = set()

    for line in lines:

        cleaned = line.strip()

        if cleaned and cleaned not in seen:

            unique_lines.append(cleaned)

            seen.add(cleaned)

    return "\n".join(unique_lines)




    
import re
from spellchecker import SpellChecker


spell = SpellChecker()

# Common medical words to protect
MEDICAL_TERMS = {
    "diabetes",
    "hypertension",
    "metformin",
    "cardiology",
    "hbA1c",
    "nephropathy",
    "icd",
    "cpt"
}


def correct_spelling(text):

    corrected_words = []

    for word in text.split():

        clean_word = word.lower()

        # Skip medical terms
        if clean_word in MEDICAL_TERMS:
            corrected_words.append(word)
            continue

        # Skip codes/numbers
        if re.match(r"^[A-Z0-9.-]+$", word):
            corrected_words.append(word)
            continue

        corrected = spell.correction(word)

        corrected_words.append(corrected if corrected else word)

    return " ".join(corrected_words)


def clean_text(text):

    if not text:
        return ""

    text = remove_duplicate_lines(text)

    text = re.sub(r"\s+", " ", text)

    text = re.sub(r"[^\w\s.,:;!?()%/-]", "", text)

    text = re.sub(r"\.{2,}", ".", text)

    text = re.sub(r"\s{2,}", " ", text)

    text = re.sub(r"[^\w\s.,:;!?()%/-]", " ", text)

    text = re.sub(r"\s+", " ", text)

    text = correct_spelling(text)
     
    return text.strip()