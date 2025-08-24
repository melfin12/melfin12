import os
from src.pdf_utils import create_pdf, merge_pdfs
from PyPDF2 import PdfReader

def test_create_pdf():
    output_path = "test_output.pdf"
    text = "This is a test."
    create_pdf(output_path, text)

    assert os.path.exists(output_path)

    # Check if the PDF is not empty
    assert os.path.getsize(output_path) > 0

    # Clean up
    os.remove(output_path)

def test_merge_pdfs():
    # Create two dummy PDFs to merge
    pdf1_path = "test1.pdf"
    pdf2_path = "test2.pdf"
    create_pdf(pdf1_path, "This is the first PDF.")
    create_pdf(pdf2_path, "This is the second PDF.")

    output_path = "merged.pdf"
    merge_pdfs([pdf1_path, pdf2_path], output_path)

    assert os.path.exists(output_path)

    # Check if the merged PDF has 2 pages
    with open(output_path, "rb") as f:
        reader = PdfReader(f)
        assert len(reader.pages) == 2

    # Clean up
    os.remove(pdf1_path)
    os.remove(pdf2_path)
    os.remove(output_path)
