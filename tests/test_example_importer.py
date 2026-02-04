from __future__ import annotations

from pathlib import Path

from ingestion.importers.example_importer.schema import ExampleRecordV1
from ingestion.runner import run_ingestion


def test_example_importer_end_to_end():
    fixture_path = Path(__file__).parent / "fixtures" / "example_input.csv"
    result = run_ingestion("example_importer", fixture_path)

    assert result.importer == "example_importer"
    assert result.loaded_count == 3
    assert isinstance(result.records[0], ExampleRecordV1)
    assert result.records[0].normalized_name == "alice"
    assert result.records[0].amount_cents == 1050
