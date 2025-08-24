import argparse
from src.pdf_utils import create_pdf, merge_pdfs
from src.docx_utils import create_docx, merge_docx
from src.ai_utils import generate_text

def main():
    parser = argparse.ArgumentParser(description="AI Document Creator")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Create PDF command
    parser_create_pdf = subparsers.add_parser("create-pdf", help="Create a PDF file.")
    parser_create_pdf.add_argument("--text", required=True, help="Text to include in the PDF.")
    parser_create_pdf.add_argument("--output", required=True, help="Output PDF file path.")

    # Merge PDFs command
    parser_merge_pdfs = subparsers.add_parser("merge-pdfs", help="Merge PDF files.")
    parser_merge_pdfs.add_argument("--inputs", nargs="+", required=True, help="Input PDF files.")
    parser_merge_pdfs.add_argument("--output", required=True, help="Output PDF file path.")

    # Create DOCX command
    parser_create_docx = subparsers.add_parser("create-docx", help="Create a DOCX file.")
    parser_create_docx.add_argument("--text", required=True, help="Text to include in the DOCX.")
    parser_create_docx.add_argument("--output", required=True, help="Output DOCX file path.")

    # Merge DOCX command
    parser_merge_docx = subparsers.add_parser("merge-docx", help="Merge DOCX files.")
    parser_merge_docx.add_argument("--inputs", nargs="+", required=True, help="Input DOCX files.")
    parser_merge_docx.add_argument("--output", required=True, help="Output DOCX file path.")

    # Create PDF with AI command
    parser_create_pdf_ai = subparsers.add_parser("create-pdf-ai", help="Create a PDF file with AI-generated text.")
    parser_create_pdf_ai.add_argument("--prompt", required=True, help="Prompt for the AI to generate text.")
    parser_create_pdf_ai.add_argument("--output", required=True, help="Output PDF file path.")

    # Create DOCX with AI command
    parser_create_docx_ai = subparsers.add_parser("create-docx-ai", help="Create a DOCX file with AI-generated text.")
    parser_create_docx_ai.add_argument("--prompt", required=True, help="Prompt for the AI to generate text.")
    parser_create_docx_ai.add_argument("--output", required=True, help="Output DOCX file path.")

    args = parser.parse_args()

    if args.command == "create-pdf":
        create_pdf(args.output, args.text)
    elif args.command == "merge-pdfs":
        merge_pdfs(args.inputs, args.output)
    elif args.command == "create-docx":
        create_docx(args.output, args.text)
    elif args.command == "merge-docx":
        merge_docx(args.inputs, args.output)
    elif args.command == "create-pdf-ai":
        text = generate_text(args.prompt)
        create_pdf(args.output, text)
    elif args.command == "create-docx-ai":
        text = generate_text(args.prompt)
        create_docx(args.output, text)

if __name__ == "__main__":
    main()
