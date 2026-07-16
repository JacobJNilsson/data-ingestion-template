# Data Ingestion Template

A minimal, explicit, schema-first template for ingesting structured data files into a datastore. Designed to be cloned and extended with new importers, including by autonomous AI agents.

## What This Repo Provides

- CLI-first ingestion runner with dynamic importer loading
- Explicit, versioned schemas using Pydantic v2
- Typed error hierarchy (`IngestionIOError`, `IngestionValidationError`)
- Example CSV importer with a full end-to-end test

## Quick Start

```bash
# Install
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

# Run the example ingestion
python scripts/run_ingestion.py --importer example_importer --input tests/fixtures/example_input.csv

# Or use the installed console script
ingest --importer example_importer --input tests/fixtures/example_input.csv

# Run tests
pytest
```

### Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | General ingestion error |
| 2 | Validation error |
| 3 | IO error |

## Pipeline

Each importer follows a strict **Load -> Validate -> Transform -> Load** pattern:

1. **Load**: Read raw data from file into dictionaries
2. **Validate**: Parse each row through a Pydantic model, collecting all errors
3. **Transform**: Convert validated rows into enriched output records
4. **Load (destination)**: Write records to a datastore (currently a passthrough stub)

## Repository Structure

```
ingestion/
  runner.py               CLI arg parser and orchestrator
  validation.py           Generic Pydantic row validator
  errors.py               Typed error hierarchy
  config.py               IngestionConfig dataclass
  importers/
    example_importer/     Reference importer (CSV -> enriched records)
      schema.py           Pydantic models (ExampleRowV1, ExampleRecordV1)
      load.py             File reader and destination writer
      validate.py         Row validation
      transform.py        Row transformation
schemas/                  Optional JSON Schema reference artifacts
scripts/                  CLI entrypoints
tests/                    End-to-end tests and fixtures
```

## Adding a New Importer

1. Create a new module under `ingestion/importers/<name>/`.
2. Define a Pydantic schema model (versioned, e.g., `v1`).
3. Implement `load.py`, `transform.py`, `validate.py` following the example importer.
4. Add a fixture under `tests/fixtures/` and an end-to-end test.
5. Update this README with new usage instructions.

## Tech Stack

- Python 3.10+
- Pydantic v2 for schema validation
- pytest for testing
- No external dependencies beyond Pydantic

## Design Principles

- One ingestion = one importer
- Schemas are explicit and versioned
- Fail loudly and clearly
- No interactive prompts during ingestion
