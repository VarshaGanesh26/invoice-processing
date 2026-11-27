
from src.processor import process_invoice

invoice, results, decision = process_invoice(
    "invoices/review_invoice.pdf"
)

print("\n========== FINAL OUTPUT ==========")

print("Invoice:", invoice)

for result in results:
    print(result)

print("\nFINAL DECISION:", decision)
