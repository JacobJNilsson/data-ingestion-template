from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ingestion.errors import IngestionError, IngestionIOError, IngestionValidationError
from ingestion.runner import run_ingestion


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
