#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

import pymupdf


def extract_text(pdf_path: Path, ocr: bool = False, dpi: int = 150) -> str:
    parts = []
    with pymupdf.open(pdf_path) as doc:
        for i, page in enumerate(doc):
            if ocr:
                tp = page.get_textpage_ocr(language="eng", dpi=dpi, full=True)
                text = page.get_text("text", textpage=tp)
            else:
                text = page.get_text("text")
            if text.strip():
                parts.append(f"\n--- Page {i + 1} of {doc.page_count} ---\n{text}")
            if ocr:
                print(f"  OCR'd page {i + 1} of {doc.page_count}", file=sys.stderr)
    return "".join(parts).strip()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract text from a PDF, fully locally using PyMuPDF."
    )
    parser.add_argument(
        "pdf",
        nargs="*",
        type=Path,
        help="Absolute path(s) to PDF file(s). Prompts if none given.",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Write extracted text to a .txt file instead of stdout",
    )
    parser.add_argument(
        "--ocr",
        action="store_true",
        help="OCR the pages with Tesseract to read text inside images",
    )
    parser.add_argument(
        "--dpi",
        type=int,
        default=150,
        help="Rendering resolution for OCR (default: 150)",
    )
    args = parser.parse_args()

    pdfs = args.pdf
    if not pdfs:
        pdfs = [Path(input("Enter absolute path to PDF: ").strip())]

    for pdf_path in pdfs:
        if not pdf_path.is_file():
            print(f"Error: file not found: {pdf_path}", file=sys.stderr)
            sys.exit(1)
        if pdf_path.suffix.lower() != ".pdf":
            print(f"Error: not a PDF file: {pdf_path}", file=sys.stderr)
            sys.exit(1)

        text = extract_text(pdf_path, ocr=args.ocr, dpi=args.dpi)
        if args.output:
            args.output.write_text(text + "\n", encoding="utf-8")
            print(f"Wrote {len(text)} chars to {args.output}")
        else:
            print(text)


if __name__ == "__main__":
    main()
