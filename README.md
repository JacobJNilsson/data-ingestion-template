# Data Ingestion Template

A minimal, explicit, schema-first template for ingesting structured data files into a datastore. This repository is designed to be safely modified by autonomous agents.

## What this repo provides
- CLI-first ingestion runner
- Explicit, versioned schemas using Pydantic
- Clear, typed error handling
- Example CSV importer with a full end-to-end test

## Quick start

### Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

### Run the example ingestion

```bash
python scripts/run_ingestion.py --importer example_importer --input tests/fixtures/example_input.csv
```

### Run tests

```bash
pytest
```

## Repository structure

- `ingestion/`: Core runner and shared utilities
- `ingestion/importers/`: Importer modules (one ingestion per module)
- `schemas/`: JSON schema artifacts (optional reference, tests use Pydantic models)
- `tests/`: End-to-end ingestion tests and fixtures
- `scripts/`: CLI entrypoints

## Adding a new importer

1. Create a new module under `ingestion/importers/<name>/`.
2. Define a Pydantic schema model (versioned, e.g., `v1`).
3. Implement `load.py`, `transform.py`, `validate.py` following the example importer.
4. Add a fixture under `tests/fixtures/` and an end-to-end test.
5. Update this README with new usage instructions.

## Design principles
- One ingestion = one importer
- Schemas are explicit and versioned
- Fail loudly and clearly
- No interactive prompts during ingestion
