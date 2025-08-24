from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def create_pdf(output_path: str, text: str):
    """
    Creates a simple PDF with the given text.

    Args:
        output_path: The path to save the PDF file to.
        text: The text to write to the PDF.
    """
    c = canvas.Canvas(output_path, pagesize=letter)
    width, height = letter

    # Simple text object
    textobject = c.beginText()
    textobject.setTextOrigin(50, height - 50)
    textobject.setFont("Helvetica", 12)

    lines = text.split('\\n')
    for line in lines:
        textobject.textLine(line)

    c.drawText(textobject)
    c.save()
    print(f"PDF created successfully at {output_path}")


from PyPDF2 import PdfMerger

def merge_pdfs(input_paths: list[str], output_path: str):
    """
    Merges multiple PDF files into a single PDF.

    Args:
        input_paths: A list of paths to the PDF files to merge.
        output_path: The path to save the merged PDF file to.
    """
    merger = PdfMerger()
    for pdf in input_paths:
        merger.append(pdf)

    merger.write(output_path)
    merger.close()
    print(f"PDFs merged successfully into {output_path}")
