
from src.extractor import extract_text_from_pdf
from src.llm_extractor import extract_invoice_fields_with_llm
from src.validator import validate_invoice

from src.database import (
    create_database,
    check_duplicate,
    save_invoice
)

import pandas as pd


def process_invoice(file_path, progress_callback=None):

    def report(message):
        if progress_callback:
            progress_callback(message)

    print("\nStarting invoice processing...")

    # Step 1: Extract text

    print("Step 1: Extracting invoice text...")

    text = extract_text_from_pdf(file_path)

    report("Invoice text extracted successfully.")

    # Step 2: Extract invoice fields

    print("Step 2: Extracting invoice fields...")

    try:
        invoice = extract_invoice_fields_with_llm(text)

    except Exception as error:
        print("LLM extraction failed:", error)
        print("Using rule-based extraction instead.")

        from src.field_extractor import extract_invoice_fields

        invoice = extract_invoice_fields(text)
    print("Extracted invoice:", invoice)

    report("Invoice fields extracted successfully.")

    # Step 3: Check for duplicates

    print("Step 3: Checking duplicates...")

    create_database()

    if invoice["invoice_number"] and check_duplicate(invoice["invoice_number"]):

        print("Duplicate invoice detected!")

        results = [{
            "check": "Duplicate Check",
            "status": "FAILED",
            "reason": "This invoice number has already been processed"
        }]

        save_invoice(
            invoice,
            "REJECT",
            "Duplicate invoice number"
        )

        report("Duplicate invoice detected. Attempt saved as REJECT.")

        return invoice, results, "REJECT"

    report("Duplicate check passed.")

    # Step 4: Validate against purchase order

    print("Step 4: Validating invoice...")

    purchase_orders = pd.read_csv("data/purchase_orders.csv")

    results, decision = validate_invoice(invoice, purchase_orders)

    report("Invoice validation completed.")

    # Step 5: Get decision reason

    failed_checks = []

    for result in results:

        if result["status"] == "FAILED":
            failed_checks.append(result["reason"])

    if failed_checks:
        decision_reason = "; ".join(failed_checks)

    else:
        decision_reason = "All validation checks passed"

    # Step 6: Save processing result

    print("Step 6: Saving processing result...")

    if invoice["invoice_number"]:

        save_invoice(
            invoice,
            decision,
            decision_reason
        )

    report("Processing result saved successfully.")

    print("\nProcessing completed!")

    return invoice, results, decision

