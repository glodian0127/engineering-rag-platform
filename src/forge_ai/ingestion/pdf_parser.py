import hashlib
from pathlib import Path

import pymupdf

from forge_ai.documents.models import IngestedDocument, ParsedPage
from forge_ai.ingestion.exceptions import (
    DocumentReadError,
    EmptyDocumentError,
    UnsupportedDocumentError,
)


def _validate_pdf_path(path: Path) -> Path:
    resolved_path = path.expanduser().resolve()

    if not resolved_path.exists():
        raise DocumentReadError(f"Document does not exist: {resolved_path}")
    if not resolved_path.is_file():
        raise DocumentReadError(f"Document is not a file: {resolved_path}")
    if resolved_path.suffix.lower() != ".pdf":
        raise UnsupportedDocumentError(
            f"Only PDF documents are supported: {resolved_path}"
        )

    return resolved_path


def _document_id(path: Path) -> str:
    """Return a stable identifier derived from the exact source bytes."""
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    return digest[:24]


def parse_pdf(path: Path) -> IngestedDocument:
    """Extract non-empty pages while preserving source and page metadata."""
    source_path = _validate_pdf_path(path)

    try:
        document_id = _document_id(source_path)
        # PyMuPDF does not currently publish complete typing for its open factory.
        with pymupdf.open(source_path) as pdf:  # type: ignore[no-untyped-call]
            total_pages = pdf.page_count
            pages = tuple(
                ParsedPage(
                    document_id=document_id,
                    source_path=source_path,
                    filename=source_path.name,
                    page_number=index + 1,
                    text=text,
                )
                for index, page in enumerate(pdf)
                if (text := page.get_text("text").strip())
            )
    except (OSError, RuntimeError, ValueError) as exc:
        raise DocumentReadError(f"Unable to read PDF: {source_path}") from exc

    if total_pages < 1 or not pages:
        raise EmptyDocumentError(f"PDF contains no extractable text: {source_path}")

    return IngestedDocument(
        document_id=document_id,
        source_path=source_path,
        filename=source_path.name,
        total_pages=total_pages,
        pages=pages,
    )
