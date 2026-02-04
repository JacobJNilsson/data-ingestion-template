# AGENT.md

This repository is a canonical, minimal template for building data file ingestion pipelines into a target datastore.
It is intended to be cloned and modified by autonomous agents.

## Core concepts

**Importer**: A single, explicit module that ingests one specific data file type or dataset.
An importer owns its schema, loading, transformation, and validation logic, and is wired to the CLI runner.

**Done (for an ingestion task)**:
- A new importer exists under `ingestion/importers/<name>/`.
- The importer has an explicit, versioned schema.
- The importer reads a data file, validates rows, transforms to a typed model, and loads (or simulates loading) into a datastore.
- The CLI can run the importer end-to-end without any user prompts.
- Tests cover the full ingestion flow and pass.

## Non-negotiable agent rules

- Do not ask humans questions. Make reasonable assumptions and document them.
- If you encounter limitations (missing data, unclear requirements, failing dependencies), write a brief report in the pull request or in a new `reports/` markdown file.
- Prefer correctness over performance.

## Allowed modifications when adding a new ingestion

- Add a new importer module under `ingestion/importers/`.
- Add or extend schemas under `schemas/`.
- Add or extend tests and fixtures under `tests/`.
- Update `README.md` with the new importer instructions.

## Do not modify

- Core runner and shared utilities (`ingestion/runner.py`, `ingestion/validation.py`, `ingestion/errors.py`) unless a new importer requires a clearly documented enhancement.
- Existing importers for other datasets unless you are fixing a bug.

## Reporting

When limitations are encountered, create `reports/<date>-<short-topic>.md` with:
- What failed or was unclear
- Assumptions made
- Impact on correctness
- Suggested follow-ups
