
import pandas as pd
from datetime import datetime
from difflib import get_close_matches


def validate_invoice(invoice, purchase_orders):

    results = []

    # 1. Check required fields

    required_fields = [
        "invoice_number",
        "invoice_date",
        "vendor_name",
        "po_number",
        "subtotal",
        "tax",
        "total_amount",
        "currency"
    ]

    missing_fields = []

    for field in required_fields:
        if invoice.get(field) is None or invoice.get(field) == "":
            missing_fields.append(field)

    if missing_fields:
        results.append({
            "check": "Required Fields",
            "status": "FAILED",
            "reason": f"Missing fields: {', '.join(missing_fields)}"
        })
        return results, "REVIEW"

    results.append({
        "check": "Required Fields",
        "status": "PASSED",
        "reason": "All required fields are present"
    })

    # 2. Check invoice date

    try:
        invoice_date = datetime.strptime(
            invoice["invoice_date"], "%d-%m-%Y"
        ).date()

        current_date = datetime.today().date()

        if invoice_date > current_date:
            results.append({
                "check": "Invoice Date",
                "status": "FAILED",
                "reason": "Invoice date is in the future"
            })
            return results, "REVIEW"

        results.append({
            "check": "Invoice Date",
            "status": "PASSED",
            "reason": "Invoice date is valid"
        })

    except ValueError:
        results.append({
            "check": "Invoice Date",
            "status": "FAILED",
            "reason": "Invoice date is invalid or uses an unsupported format"
        })
        return results, "REVIEW"

    # 3. Check PO matching

    matching_po = purchase_orders[
        purchase_orders["po_number"] == invoice["po_number"]
    ]

    if matching_po.empty:

        available_pos = purchase_orders["po_number"].tolist()

        possible_match = get_close_matches(
            invoice["po_number"],
            available_pos,
            n=1,
            cutoff=0.8
        )

        if possible_match:
            results.append({
                "check": "PO Matching",
                "status": "FAILED",
                "reason": f"Possible OCR error: extracted {invoice['po_number']}, but found a close match {possible_match[0]}"
            })
            return results, "REVIEW"

        results.append({
            "check": "PO Matching",
            "status": "FAILED",
            "reason": "Purchase order not found"
        })
        return results, "REJECT"

    results.append({
        "check": "PO Matching",
        "status": "PASSED",
        "reason": "Purchase order found"
    })

    po = matching_po.iloc[0]

    # 4. Check PO status

    if po["status"] != "Approved":
        results.append({
            "check": "PO Status",
            "status": "FAILED",
            "reason": "Purchase order is not approved"
        })
        return results, "REJECT"

    results.append({
        "check": "PO Status",
        "status": "PASSED",
        "reason": "Purchase order is approved"
    })

    # 5. Check vendor name

    if invoice["vendor_name"].strip().lower() != po["vendor_name"].strip().lower():
        results.append({
            "check": "Vendor Matching",
            "status": "FAILED",
            "reason": "Invoice vendor does not match PO vendor"
        })
        return results, "REVIEW"

    results.append({
        "check": "Vendor Matching",
        "status": "PASSED",
        "reason": "Vendor matches"
    })

    # 6. Check currency

    if invoice["currency"].strip().upper() != str(po["currency"]).strip().upper():
        results.append({
            "check": "Currency Matching",
            "status": "FAILED",
            "reason": "Invoice currency does not match PO currency"
        })
        return results, "REVIEW"

    results.append({
        "check": "Currency Matching",
        "status": "PASSED",
        "reason": "Invoice currency matches PO currency"
    })

    # 7. Check subtotal + tax = total amount

    expected_total = invoice["subtotal"] + invoice["tax"]
    difference = abs(expected_total - invoice["total_amount"])

    if difference > 1:
        results.append({
            "check": "Total Amount Calculation",
            "status": "FAILED",
            "reason": f"Subtotal + tax does not match total amount. Expected {expected_total:.2f}, found {invoice['total_amount']:.2f}"
        })
        return results, "REVIEW"

    results.append({
        "check": "Total Amount Calculation",
        "status": "PASSED",
        "reason": "Subtotal + tax matches total amount"
    })

    # 8. Check invoice amount against PO amount

    invoice_amount = invoice["subtotal"]
    po_amount = float(po["po_amount"])

    difference = abs(invoice_amount - po_amount)
    tolerance = po_amount * 0.02

    if difference > tolerance:
        results.append({
            "check": "Amount Matching",
            "status": "FAILED",
            "reason": f"Amount difference is {difference:.2f}, exceeding 2% tolerance"
        })
        return results, "REVIEW"

    results.append({
        "check": "Amount Matching",
        "status": "PASSED",
        "reason": "Invoice amount is within 2% PO tolerance"
    })

    return results, "APPROVE"

