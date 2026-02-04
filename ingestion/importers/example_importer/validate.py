from __future__ import annotations

from ingestion.importers.example_importer.schema import ExampleRowV1
from ingestion.validation import validate_rows as _validate_rows


def validate_rows(rows: list[dict]) -> list[ExampleRowV1]:
    return _validate_rows(rows, ExampleRowV1)
