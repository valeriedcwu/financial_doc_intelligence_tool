# 📄 Financial Document Intelligence Tool

A lightweight Python tool that ingests multi-page financial PDFs and extracts structured analytical fields using LLM APIs — revenue growth, EBITDA margins, key risks, and management tone.

Built as a practical automation for investment research workflows: drop in any earnings report or board resolution, get investment-ready JSON output.

---

## Example Output

Input: TSMC FY2025 Management Report (7 pages)

```json
{
  "revenue_growth": {
    "4Q25_qoq_pct": 5.7,
    "4Q25_yoy_pct": 20.5,
    "2025_vs_2024_annual_pct": 31.6,
    "notes": "4Q25 net revenue increased 5.7% QoQ and 20.5% YoY. Full-year 2025 net revenue increased 31.6% vs 2024."
  },
  "ebitda_margin": {
    "4Q25_pct": 69.5,
    "FY2025_pct": 68.9,
    "calculation_notes": "EBITDA approximated as Operating Income + D&A. Model derives from components rather than relying on stated figures."
  },
  "key_risks": [
    "Foreign exchange volatility partially offsetting revenue gains",
    "Margin dilution from overseas fab expansion",
    "Geographic concentration (~74-75% revenue from North America)",
    "High capex requirements (US$40.9bn in 2025)"
  ],
  "management_tone": "positive"
}
```

---

## How It Works

```
PDF File
   └─▶ pdfplumber  (text extraction, all pages)
           └─▶ LLM API  (structured prompt → JSON)
                   └─▶ Parsed JSON output
```

The prompt instructs the model to derive metrics from components where possible (e.g. EBITDA = Operating Income + D&A) rather than copying stated figures — improving reliability on documents that don't explicitly report all fields.

---

## Usage

```python
from analyzer import analyze_document

result = analyze_document("earnings_report.pdf")
print(result)
# Returns structured JSON with financial metrics
```

Or run directly:
```bash
python analyzer.py --file earnings_report.pdf
```

---

## Setup

```bash
pip install pdfplumber portkey-ai
```

Configure your API endpoint in a `.env` file:
```
PORTKEY_BASE_URL=https://ai-gateway.apps.cloud.rt.nyu.edu/v1
PORTKEY_API_KEY=your_key_here
```

---

## File Structure

```
├── analyzer.py
├── prompts.py
├── requirements.txt
├── .env.example
├── examples/
│   └── sample_output.json
└── README.md
```

---

## Design Notes

**Why separate prompts.py?** Prompt engineering is iterative. Keeping prompts in a dedicated file makes it easy to version, test, and hand off to non-developers who want to adjust extraction fields.

**Why not just use ChatGPT manually?** This is designed for batch processing and integration — outputs are structured JSON that can feed directly into spreadsheets, databases, or downstream tools without manual copy-paste.

**Tested on:** TSMC earnings reports, board resolutions. Works on any document with financial narrative — accuracy improves on structured reports vs. free-form text.

---

*Built with Python 3.11, pdfplumber, Portkey AI gateway (Vertex AI / GPT backend)*
