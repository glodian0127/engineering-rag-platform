import argparse
from collections.abc import Sequence
from pathlib import Path

from forge_ai.ingestion.exceptions import IngestionError
from forge_ai.ingestion.pdf_parser import parse_pdf


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Extract and validate text from one PDF document."
    )
    parser.add_argument("path", type=Path, help="Path to a PDF document")
    return parser


def run(arguments: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(arguments)

    try:
        document = parse_pdf(args.path)
    except IngestionError as exc:
        print(f"Ingestion failed: {exc}")
        return 1

    print(f"Document ID: {document.document_id}")
    print(f"Source: {document.source_path}")
    print(f"PDF pages: {document.total_pages}")
    print(f"Pages with extractable text: {len(document.pages)}")
    print(f"Extracted characters: {sum(len(page.text) for page in document.pages)}")
    return 0


def main() -> None:
    raise SystemExit(run())
