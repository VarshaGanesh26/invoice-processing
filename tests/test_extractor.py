
from src.extractor import extract_text_from_pdf

text = extract_text_from_pdf("invoices/sample_invoice.pdf")

print("\n========== EXTRACTED INVOICE TEXT ==========\n")
print(text)
print("\n============================================")
