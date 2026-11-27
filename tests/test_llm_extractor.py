
from src.extractor import extract_text_from_pdf
from src.llm_extractor import extract_invoice_fields_with_llm

text = extract_text_from_pdf("invoices/scanned_invoice.pdf")

invoice = extract_invoice_fields_with_llm(text)

print("\nLLM Extracted Invoice:")
print(invoice)
