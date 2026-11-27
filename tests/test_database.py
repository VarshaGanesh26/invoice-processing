
from src.database import (
    create_database,
    check_duplicate,
    save_invoice
)

create_database()

invoice = {
    "invoice_number": "INV-001",
    "vendor_name": "ABC Technologies",
    "total_amount": 53100
}

print("Before saving:", check_duplicate("INV-001"))

save_invoice(invoice, "REVIEW")

print("After saving:", check_duplicate("INV-001"))
