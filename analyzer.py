import argparse
import json
import os

import pdfplumber
from dotenv import load_dotenv
from portkey_ai import Portkey
from prompts import PE_ANALYST_SYSTEM, PE_ANALYST_USER

load_dotenv()

MODEL = "@vertexai/gemini-2.5-flash"


def get_client() -> Portkey:
    return Portkey(
        base_url=os.getenv("PORTKEY_BASE_URL"),
        api_key=os.getenv("PORTKEY_API_KEY"),
        timeout=120.0,
    )


def extract_text(filepath: str) -> str:
    """Extract full text from all pages of a PDF."""
    with pdfplumber.open(filepath) as pdf:
        return "\n".join(page.extract_text() or "" for page in pdf.pages)


def analyze_document(filepath: str) -> dict:
    """
    Ingest a financial PDF and return structured analytical fields as a dict.

    Parameters
    ----------
    filepath : str
        Path to the PDF file.

    Returns
    -------
    dict
        Parsed JSON with revenue_growth, ebitda_margin, key_risks, management_tone.
    """
    text = extract_text(filepath)
    client = get_client()

    completion = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": PE_ANALYST_SYSTEM},
            {"role": "user", "content": PE_ANALYST_USER.format(text=text)},
        ],
    )

    raw = completion.choices[0]["message"]["content"]

    # Strip accidental markdown fences if model ignores instructions
    clean = raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()

    return json.loads(clean)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract structured fields from a financial PDF.")
    parser.add_argument("--file", required=True, help="Path to the PDF file")
    args = parser.parse_args()

    result = analyze_document(args.file)
    print(json.dumps(result, indent=2))
