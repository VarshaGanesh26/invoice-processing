# Intelligent Invoice Processing and Purchase Order Reconciliation System

## Overview

An AI-powered invoice processing system that extracts information from PDF invoices, validates the extracted details against purchase orders, and generates an automated processing decision.

The system classifies invoices into three outcomes:

- **APPROVE:** All validation checks pass.
- **REVIEW:** Missing information, mismatches, or potential extraction errors are detected.
- **REJECT:** Duplicate invoices or invalid purchase orders are detected.

## Features

- PDF text extraction using PyMuPDF.
- OCR support for scanned invoices using Tesseract.
- Invoice field extraction using a local LLM (Qwen 2.5 3B through Ollama).
- Purchase order matching.
- Vendor and currency validation.
- Invoice date and amount validation.
- Duplicate invoice detection.
- Detection of possible OCR errors in purchase order numbers.
- SQLite database for processing history.
- Streamlit dashboard with decision metrics, filters, and searchable records.

## Tech Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Programming Language | Python |
| PDF Extraction | PyMuPDF |
| OCR | Tesseract |
| LLM | Qwen 2.5 3B |
| LLM Runtime | Ollama |
| Data Processing | Pandas |
| Database | SQLite |

## Project Structure

```text
invoice-processing/
├── app.py
├── requirements.txt
├── data/
│   ├── purchase_orders.csv
│   └── invoices.db
├── invoices/
├── outputs/
├── src/
│   ├── extractor.py
│   ├── field_extractor.py
│   ├── llm_extractor.py
│   ├── validator.py
│   ├── database.py
│   └── processor.py
└── tests/
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd invoice-processing
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
pip install ollama
```

### 4. Install Tesseract OCR

On Ubuntu:

```bash
sudo apt update
sudo apt install tesseract-ocr
```

### 5. Set up Ollama

Install Ollama, then download the model:

```bash
ollama pull qwen2.5:3b
```

Ensure the Ollama service is running.

### 6. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

## Processing Workflow

1. User uploads a PDF invoice.
2. System extracts text from the PDF.
3. OCR is used when the PDF does not contain sufficient readable text.
4. The LLM extracts invoice fields.
5. Duplicate invoice detection is performed.
6. Extracted details are validated against purchase orders.
7. The system generates an APPROVE, REVIEW, or REJECT decision.
8. Processing results are saved in SQLite and displayed in the dashboard.

## Validation Checks

- Required field verification
- Invoice date validation
- Purchase order matching
- Purchase order approval status
- Vendor matching
- Currency matching
- Subtotal and tax calculation
- Invoice amount comparison against purchase order amount
- Duplicate invoice detection

## Testing

The project includes tests for:

- Text extraction and OCR
- LLM-based field extraction
- Validation logic
- Database operations
- End-to-end invoice processing

Sample invoices are generated using the scripts in the `tests/` directory.

## Assumptions and Limitations

- Purchase orders are supplied through a CSV file.
- Invoice amounts are compared against the PO subtotal with a 2% tolerance.
- Subtotal plus tax is expected to match the invoice total, with a tolerance of 1 currency unit.
- The system uses a local LLM, so Ollama must be running.
- Invoices with uncertain or missing information are flagged for manual review.
- The system is a prototype and does not automatically execute payments.

## Future Improvements

- Human review and approval workflow.
- Support for additional invoice formats.
- Extraction confidence scores.
- More robust vendor and purchase order matching.
- Cloud database and deployment.
