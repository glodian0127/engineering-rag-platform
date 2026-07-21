from pathlib import Path

import pymupdf
import pytest

from forge_ai.ingestion.exceptions import (
    DocumentReadError,
    EmptyDocumentError,
    UnsupportedDocumentError,
)
from forge_ai.ingestion.pdf_parser import parse_pdf


def create_pdf(path: Path, page_texts: list[str]) -> None:
    with pymupdf.open() as pdf:
        for text in page_texts:
            page = pdf.new_page()
            if text:
                page.insert_text((72, 72), text)
        pdf.save(path)


def test_parse_pdf_preserves_text_and_source_metadata(tmp_path: Path) -> None:
    pdf_path = tmp_path / "battery-notes.pdf"
    create_pdf(pdf_path, ["Capacity decreases over repeated cycles.", "", "Page 3"])

    document = parse_pdf(pdf_path)

    assert document.filename == "battery-notes.pdf"
    assert document.source_path == pdf_path.resolve()
    assert document.total_pages == 3
    assert [page.page_number for page in document.pages] == [1, 3]
    assert document.pages[0].text == "Capacity decreases over repeated cycles."
    assert all(page.document_id == document.document_id for page in document.pages)


def test_document_id_is_deterministic(tmp_path: Path) -> None:
    pdf_path = tmp_path / "stable.pdf"
    create_pdf(pdf_path, ["Stable content"])

    assert parse_pdf(pdf_path).document_id == parse_pdf(pdf_path).document_id


def test_parse_pdf_rejects_missing_file(tmp_path: Path) -> None:
    with pytest.raises(DocumentReadError, match="does not exist"):
        parse_pdf(tmp_path / "missing.pdf")


def test_parse_pdf_rejects_non_pdf(tmp_path: Path) -> None:
    text_path = tmp_path / "notes.txt"
    text_path.write_text("Not a PDF", encoding="utf-8")

    with pytest.raises(UnsupportedDocumentError, match="Only PDF"):
        parse_pdf(text_path)


def test_parse_pdf_rejects_corrupt_pdf(tmp_path: Path) -> None:
    pdf_path = tmp_path / "corrupt.pdf"
    pdf_path.write_bytes(b"not really a PDF")

    with pytest.raises(DocumentReadError, match="Unable to read PDF"):
        parse_pdf(pdf_path)


def test_parse_pdf_rejects_pdf_without_text(tmp_path: Path) -> None:
    pdf_path = tmp_path / "empty.pdf"
    create_pdf(pdf_path, [""])

    with pytest.raises(EmptyDocumentError, match="no extractable text"):
        parse_pdf(pdf_path)
