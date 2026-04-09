import streamlit as st
import os
from openai import OpenAI
import pdfplumber

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.title("AI Legal Document Analyzer")

uploaded = st.file_uploader("Upload a legal PDF", type="pdf")

if uploaded:

    # Read the PDF
    with pdfplumber.open(uploaded) as pdf:
        text = ""
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text

    if not text.strip():
        st.error("No readable text found in the PDF.")
        st.stop()

    st.write("Analyzing document with AI...")

    # Agent 1 — Summary
    summary_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": f"Summarize this legal document:\n{text}"}
        ]
    )

    summary = summary_response.choices[0].message.content

    # Agent 2 — Extract Clauses
    clause_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": f"Extract the key legal clauses from this document:\n{text}"}
        ]
    )

    clauses = clause_response.choices[0].message.content

    # Agent 3 — Risk Detection
    risk_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": f"Identify risky or problematic clauses in this legal document:\n{text}"}
        ]
    )

    risks = risk_response.choices[0].message.content

    # Agent 4 — Plain English Explanation
    explain_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": f"Explain this legal document in simple English:\n{text}"}
        ]
    )

    explanation = explain_response.choices[0].message.content

    st.subheader("Summary")
    st.write(summary)

    st.subheader("Key Legal Clauses")
    st.write(clauses)

    st.subheader("Risk Analysis")
    st.write(risks)

    st.subheader("Plain English Explanation")
    st.write(explanation)