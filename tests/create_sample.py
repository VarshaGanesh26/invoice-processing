
import pymupdf

document = pymupdf.open()

page = document.new_page()

invoice_text = """
ABC TECHNOLOGIES
GSTIN: 07ABCDE1234F1Z5

INVOICE

PO Number: PO001
Invoice Number: INV-018
Invoice Date: 27-11-2026
Vendor: ABC Technologies
Description: Software Development Services

Subtotal: 50000
GST: 9000
Total Amount: 59000

Payment Terms: Net 30
"""

page.insert_text(
    (70, 80),
    invoice_text,
    fontsize=12
)

document.save("invoices/review_invoice.pdf")
document.close()

print("Sample invoice created!")
