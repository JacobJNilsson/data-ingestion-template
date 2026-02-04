from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable

from ingestion.errors import IngestionIOError
from ingestion.importers.example_importer.schema import ExampleRecordV1


def read_rows(input_path: Path) -> list[dict[str, str]]:
    try:
        with input_path.open("r", encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            return [row for row in reader]
    except FileNotFoundError as exc:
        raise IngestionIOError("Input file not found", details=str(exc)) from exc
    except OSError as exc:
        raise IngestionIOError("Failed to read input file", details=str(exc)) from exc


def simulate_load(records: Iterable[ExampleRecordV1]) -> list[ExampleRecordV1]:
    return list(records)
