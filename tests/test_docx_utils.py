import os
from src.docx_utils import create_docx, merge_docx
from docx import Document

def test_create_docx():
    output_path = "test_output.docx"
    text = "This is a test."
    create_docx(output_path, text)

    assert os.path.exists(output_path)

    # Check if the DOCX is not empty
    assert os.path.getsize(output_path) > 0

    # Clean up
    os.remove(output_path)

def test_merge_docx():
    # Create two dummy DOCX files to merge
    docx1_path = "test1.docx"
    docx2_path = "test2.docx"
    create_docx(docx1_path, "This is the first document.")
    create_docx(docx2_path, "This is the second document.")

    output_path = "merged.docx"
    merge_docx([docx1_path, docx2_path], output_path)

    assert os.path.exists(output_path)

    # Check if the merged document contains text from both source documents
    merged_doc = Document(output_path)
    full_text = "\\n".join([p.text for p in merged_doc.paragraphs])
    assert "This is the first document." in full_text
    assert "This is the second document." in full_text

    # Clean up
    os.remove(docx1_path)
    os.remove(docx2_path)
    os.remove(output_path)
