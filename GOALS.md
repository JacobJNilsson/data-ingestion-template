# GOALS.md

## Short-term goals (this repository)
- Provide a minimal, explicit, schema-first template for ingesting structured data files into a datastore.
- Make ingestion flows boring, testable, and safe for autonomous modification.
- Ensure a CLI-first execution model with no interactive prompts.
- Establish a pattern for explicit schemas, clear error handling, and full-flow tests.

## Medium-term goals (many importers)
- Support many importer modules, each independently testable and maintainable.
- Encourage consistent schema versioning and evolution across importers.
- Enable predictable onboarding for agents and humans to add new ingestion pipelines quickly.

## Non-goals
- This is not a data platform.
- This is not an orchestration system or workflow engine.
- This is not a streaming or real-time ingestion system.
- This does not include web scraping or ingestion from websites.
