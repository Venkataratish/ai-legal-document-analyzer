# AI Legal Document Analyzer

This project demonstrates AI model orchestration for analyzing legal documents.

Users upload a PDF and the system automatically performs:

- Document summarization
- Legal clause extraction
- Risk detection
- Plain English explanation

## Tech Stack

- Python
- Streamlit
- OpenAI GPT-4o-mini
- pdfplumber

## Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the app:

```bash
streamlit run app.py
```

## Status

Educational project — not legal advice. It uses OpenAI GPT-4o-mini, so running it requires OpenAI API access. No accuracy benchmarks are claimed. A sample service agreement PDF (`sample_service_agreement.pdf`) is included for trying it out.
