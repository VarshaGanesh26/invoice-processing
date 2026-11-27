
import sqlite3
from datetime import datetime


def create_database():

    connection = sqlite3.connect("data/invoices.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS processed_invoices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            invoice_number TEXT,
            vendor_name TEXT,
            total_amount REAL,
            decision TEXT
        )
    """)

    # Add new columns to existing databases if they do not exist

    cursor.execute("PRAGMA table_info(processed_invoices)")

    columns = [column[1] for column in cursor.fetchall()]

    if "processing_time" not in columns:
        cursor.execute("""
            ALTER TABLE processed_invoices
            ADD COLUMN processing_time TEXT
        """)

    if "decision_reason" not in columns:
        cursor.execute("""
            ALTER TABLE processed_invoices
            ADD COLUMN decision_reason TEXT
        """)

    connection.commit()
    connection.close()


def check_duplicate(invoice_number):

    connection = sqlite3.connect("data/invoices.db")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM processed_invoices WHERE invoice_number = ?",
        (invoice_number,)
    )

    result = cursor.fetchone()

    connection.close()

    return result is not None


def save_invoice(invoice, decision, reason=""):

    connection = sqlite3.connect("data/invoices.db")

    cursor = connection.cursor()

    processing_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    cursor.execute("""
        INSERT INTO processed_invoices
        (invoice_number, vendor_name, total_amount, decision,
         processing_time, decision_reason)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        invoice["invoice_number"],
        invoice["vendor_name"],
        invoice["total_amount"],
        decision,
        processing_time,
        reason
    ))

    connection.commit()
    connection.close()

