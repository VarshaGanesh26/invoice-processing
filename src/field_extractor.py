
import re


def extract_field(patterns, text):

    for pattern in patterns:

        match = re.search(
            pattern,
            text,
            re.IGNORECASE | re.MULTILINE
        )

        if match:
            return match.group(1).strip()

    return None


def extract_amount(patterns, text):

    value = extract_field(patterns, text)

    if value:

        value = value.replace(",", "")
        value = value.replace("₹", "")
        value = value.replace("$", "")
        value = value.strip()

        try:
            return float(value)

        except ValueError:
            return None

    return None


def extract_invoice_fields(text):

    invoice = {}

    invoice["invoice_number"] = extract_field([
        r"^\s*(?:Invoice Number|Invoice No\.?|Bill Number|Bill No\.?|Invoice ID)\s*[:#-]\s*(.+?)\s*$"
    ], text)

    invoice["invoice_date"] = extract_field([
        r"^\s*(?:Invoice Date|Bill Date|Date)\s*[:#-]\s*(.+?)\s*$"
    ], text)

    invoice["vendor_name"] = extract_field([
        r"^\s*(?:Vendor|Vendor Name|Supplier|Supplier Name)\s*[:#-]\s*(.+?)\s*$"
    ], text)

    invoice["po_number"] = extract_field([
        r"^\s*(?:PO Number|PO No\.?|Purchase Order Number|Purchase Order No\.?)\s*[:#-]\s*(.+?)\s*$"
    ], text)

    invoice["subtotal"] = extract_amount([
        r"^\s*(?:Subtotal|Sub Total|Taxable Amount)\s*[:#-]\s*[₹$]?\s*([\d,]+(?:\.\d{1,2})?)"
    ], text)

    invoice["tax"] = extract_amount([
        r"^\s*(?:GST|Tax|VAT|Total Tax)\s*[:#-]\s*[₹$]?\s*([\d,]+(?:\.\d{1,2})?)"
    ], text)

    invoice["total_amount"] = extract_amount([
        r"^\s*(?:Total Amount|Grand Total|Invoice Total|Amount Due)\s*[:#-]\s*[₹$]?\s*([\d,]+(?:\.\d{1,2})?)"
    ], text)
    
    invoice["currency"] = extract_field([
        r"^\s*(?:Currency)\s*[:#-]\s*(.+?)\s*$"
    ], text)
    return invoice

