#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

import pymupdf


def extract_text(pdf_path: Path) -> str:
    parts = []
    with pymupdf.open(pdf_path) as doc:
        for i, page in enumerate(doc):
            text = page.get_text("text")
            if text.strip():
                parts.append(f"\n--- Page {i + 1} of {doc.page_count} ---\n{text}")
    return "".join(parts).strip()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract text from a PDF, fully locally using PyMuPDF."
    )
    parser.add_argument("pdf", nargs="+", type=Path, help="Path(s) to PDF file(s)")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Write extracted text to a .txt file instead of stdout",
    )
    args = parser.parse_args()

    for pdf_path in args.pdf:
        if not pdf_path.is_file():
            print(f"Error: file not found: {pdf_path}", file=sys.stderr)
            sys.exit(1)
        if pdf_path.suffix.lower() != ".pdf":
            print(f"Error: not a PDF file: {pdf_path}", file=sys.stderr)
            sys.exit(1)

        text = extract_text(pdf_path)
        if args.output:
            args.output.write_text(text + "\n", encoding="utf-8")
            print(f"Wrote {len(text)} chars to {args.output}")
        else:
            print(text)


if __name__ == "__main__":
    main()
