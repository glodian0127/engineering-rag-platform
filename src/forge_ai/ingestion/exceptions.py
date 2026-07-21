class IngestionError(Exception):
    """Base class for expected document-ingestion failures."""


class UnsupportedDocumentError(IngestionError):
    """Raised when an input is not a supported document type."""


class DocumentReadError(IngestionError):
    """Raised when a document cannot be opened or parsed."""


class EmptyDocumentError(IngestionError):
    """Raised when a document contains no extractable text."""
