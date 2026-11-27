
import pandas as pd

from src.extractor import extract_text_from_pdf
from src.field_extractor import extract_invoice_fields
from src.validator import validate_invoice


text = extract_text_from_pdf("invoices/review_invoice.pdf")

invoice = extract_invoice_fields(text)

purchase_orders = pd.read_csv("data/purchase_orders.csv")

results, decision = validate_invoice(invoice, purchase_orders)

print("\n========== VALIDATION RESULTS ==========\n")

for result in results:
    print(f"{result['check']}: {result['status']}")
    print(f"Reason: {result['reason']}\n")

print("FINAL DECISION:", decision)

print("\n========================================")
