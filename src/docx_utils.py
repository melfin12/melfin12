from docx import Document

def create_docx(output_path: str, text: str):
    """
    Creates a simple Word document with the given text.

    Args:
        output_path: The path to save the Word document to.
        text: The text to write to the document.
    """
    document = Document()
    document.add_paragraph(text)
    document.save(output_path)
    print(f"Word document created successfully at {output_path}")


def merge_docx(input_paths: list[str], output_path: str):
    """
    Merges multiple Word documents into a single document.
    Note: This is a simple implementation that merges paragraphs.
    More complex features like styles, headers, and footers might not be preserved correctly.

    Args:
        input_paths: A list of paths to the Word documents to merge.
        output_path: The path to save the merged Word document to.
    """
    merged_document = Document()

    for path in input_paths:
        source_document = Document(path)
        for paragraph in source_document.paragraphs:
            merged_document.add_paragraph(paragraph.text)
        # Add a page break after each document except the last one
        if input_paths.index(path) < len(input_paths) - 1:
            merged_document.add_page_break()


    merged_document.save(output_path)
    print(f"Word documents merged successfully into {output_path}")
