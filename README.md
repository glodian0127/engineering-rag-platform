# ForgeAI Engineering Knowledge Platform

ForgeAI is a production-oriented engineering knowledge platform built with local
models, retrieval-augmented generation, structured data tools, evaluation, and
MCP.

## Document ingestion

Phase 1 supports text extraction from PDF documents while preserving the source
path, filename, original page number, and a deterministic document ID.

Install the locked dependencies:

```bash
uv sync
```

Run the ingestion smoke test against a local PDF:

```bash
uv run forge-ingest /absolute/path/to/document.pdf
```

The command prints an extraction summary. It does not save document contents or
create embeddings yet; those responsibilities are added in later phases.

Run the project checks:

```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run mypy src
```
