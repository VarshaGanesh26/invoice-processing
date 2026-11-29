
import ollama
import json
import os
import streamlit as st

def extract_invoice_fields_with_llm(text):

    prompt = f"""
    Extract these fields from the invoice:

    - invoice_number
    - invoice_date
    - vendor_name
    - po_number
    - subtotal
    - tax
    - total_amount
    - currency

    Rules:
    - Extract only information present in the invoice.
    - Use null for missing fields.
    - Return amounts as numbers, not strings.
    - Do not calculate or guess missing values.
    - If ₹ appears, use INR.
    - If $ appears, use USD.
    - If € appears, use EUR.
    - If £ appears, use GBP.
    - If an explicit currency code appears, use that code.
    - Never infer currency from vendor name, GSTIN, country or tax type.
    - If currency is not explicitly mentioned, return null.

    Invoice text:
    {text}
    """

    provider = os.getenv(
        "LLM_PROVIDER",
        st.secrets.get("LLM_PROVIDER", "gemini")
    ).lower()
    if provider == "gemini":

        from google import genai

        api_key = os.getenv("GEMINI_API_KEY", st.secrets.get("GEMINI_API_KEY", ""))

        if not api_key:
            raise ValueError("GEMINI_API_KEY is not configured.")

        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt,
            config={
                "response_mime_type": "application/json"
            }
        )

        invoice = json.loads(response.text)

    else:

        response = ollama.chat(
            model="qwen2.5:3b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            format="json"
        )

        invoice = json.loads(response["message"]["content"])

    return invoice

