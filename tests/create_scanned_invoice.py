
import pymupdf

# Open the original invoice
document = pymupdf.open("invoices/review_invoice.pdf")

# Create a new PDF
scanned_pdf = pymupdf.open()

for page in document:

    # Convert the page into an image
    pix = page.get_pixmap(dpi=200)

    # Create a new blank page
    new_page = scanned_pdf.new_page(
        width=page.rect.width,
        height=page.rect.height
    )

    # Insert the image instead of selectable text
    new_page.insert_image(
        new_page.rect,
        stream=pix.tobytes("png")
    )

scanned_pdf.save("invoices/scanned_invoice.pdf")

document.close()
scanned_pdf.close()

print("Scanned invoice created successfully!")
