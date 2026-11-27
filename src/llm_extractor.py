
import ollama
import json


def extract_invoice_fields_with_llm(text):

    prompt = f"""
    Extract the following fields from this invoice text:

    - invoice_number
    - invoice_date
    - vendor_name
    - po_number
    - subtotal
    - tax
    - total_amount
    - currency

    Rules:
    - Return only information present in the invoice.
    - Use null for missing fields.
    - Return amounts as numbers, not strings.
    - Do not calculate or guess missing values.
    - If the invoice contains ₹, identify the currency as INR.
    - If it contains $, identify the currency as USD.
    - If it contains €, identify the currency as EUR.
    - Never guess or infer the currency.
    - Do not infer currency from the vendor name, GSTIN, country, or tax type.
    - Only extract currency if an explicit currency code or symbol appears in the invoice.
    - If currency is not explicitly mentioned, return null.    - If it contains £, identify the currency as GBP.
    - If an explicit currency code is present, use that code.
    Invoice text:
    {text}
    """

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
