from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field


class ParsedPage(BaseModel):
    """Text and source metadata extracted from one PDF page."""

    model_config = ConfigDict(frozen=True)

    document_id: str = Field(min_length=1)
    source_path: Path
    filename: str = Field(min_length=1)
    page_number: int = Field(ge=1)
    text: str = Field(min_length=1)


class IngestedDocument(BaseModel):
    """Validated result of extracting all useful text from one PDF."""

    model_config = ConfigDict(frozen=True)

    document_id: str = Field(min_length=1)
    source_path: Path
    filename: str = Field(min_length=1)
    total_pages: int = Field(ge=1)
    pages: tuple[ParsedPage, ...] = Field(min_length=1)
