
import pymupdf
import pytesseract
from PIL import Image


def extract_text_from_pdf(file_path):

    document = pymupdf.open(file_path)

    extracted_text = ""

    for page in document:
        extracted_text += page.get_text()

    # If the PDF contains little or no readable text,
    # use OCR to read the scanned document.

    if len(extracted_text.strip()) < 50:

        extracted_text = ""

        for page in document:

            pix = page.get_pixmap(dpi=200)

            image = Image.frombytes(
                "RGB",
                [pix.width, pix.height],
                pix.samples
            )

            page_text = pytesseract.image_to_string(image)

            extracted_text += page_text + "\n"

    document.close()

    return extracted_text

