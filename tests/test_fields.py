
from src.extractor import extract_text_from_pdf
from src.field_extractor import extract_invoice_fields

text = extract_text_from_pdf("invoices/review_invoice.pdf")

invoice = extract_invoice_fields(text)

print("\n========== STRUCTURED INVOICE ==========\n")

for key, value in invoice.items():
    print(f"{key}: {value}")

print("\n========================================")
