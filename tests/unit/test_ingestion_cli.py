from pathlib import Path

import pymupdf
import pytest

from forge_ai.ingestion.cli import run


def test_cli_prints_ingestion_summary(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    pdf_path = tmp_path / "smoke.pdf"
    with pymupdf.open() as pdf:
        page = pdf.new_page()
        page.insert_text((72, 72), "Battery ingestion smoke test")
        pdf.save(pdf_path)

    assert run([str(pdf_path)]) == 0

    output = capsys.readouterr().out
    assert "Source:" in output
    assert "PDF pages: 1" in output
    assert "Pages with extractable text: 1" in output


def test_cli_returns_failure_for_missing_document(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert run([str(tmp_path / "missing.pdf")]) == 1
    assert "Ingestion failed:" in capsys.readouterr().out
