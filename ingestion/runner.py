from __future__ import annotations

import argparse
import importlib
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from ingestion.errors import IngestionError, IngestionIOError, IngestionValidationError


@dataclass(frozen=True)
class IngestionResult:
    importer: str
    input_path: Path
    loaded_count: int
    records: list[Any]


def _load_importer_module(importer: str, module_name: str):
    try:
        return importlib.import_module(f"ingestion.importers.{importer}.{module_name}")
    except ModuleNotFoundError as exc:
        raise IngestionError(
            f"Importer module not found: {importer}.{module_name}",
            details=str(exc),
        ) from exc


def run_ingestion(importer: str, input_path: Path) -> IngestionResult:
    load_module = _load_importer_module(importer, "load")
    validate_module = _load_importer_module(importer, "validate")
    transform_module = _load_importer_module(importer, "transform")

    try:
        raw_rows = load_module.read_rows(input_path)
        validated = validate_module.validate_rows(raw_rows)
        records = transform_module.transform_rows(validated)
        loaded_records = load_module.simulate_load(records)
    except IngestionError:
        raise
    except Exception as exc:
        raise IngestionError("Unexpected ingestion failure", details=str(exc)) from exc

    return IngestionResult(
        importer=importer,
        input_path=input_path,
        loaded_count=len(loaded_records),
        records=loaded_records,
    )


def _build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run a data ingestion importer.")
    parser.add_argument("--importer", required=True, help="Importer module name")
    parser.add_argument("--input", required=True, help="Input file path")
    return parser


def main() -> int:
    parser = _build_arg_parser()
    args = parser.parse_args()

    try:
        result = run_ingestion(args.importer, Path(args.input))
    except IngestionValidationError as exc:
        print(f"Validation error: {exc}", file=sys.stderr)
        return 2
    except IngestionIOError as exc:
        print(f"IO error: {exc}", file=sys.stderr)
        return 3
    except IngestionError as exc:
        print(f"Ingestion error: {exc}", file=sys.stderr)
        return 1

    print(
        f"Ingestion succeeded: importer={result.importer} "
        f"rows={result.loaded_count} input={result.input_path}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
