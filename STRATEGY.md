# STRATEGY.md

## Architectural decisions
- **Schema-first**: Each importer has an explicit, versioned schema using Pydantic models.
- **One ingestion = one importer**: Each importer is a self-contained module with its own load, transform, and validate steps.
- **CLI-first**: The ingestion runner is invoked via a simple CLI command and does not require interactive input.
- **Explicit control flow**: No hidden frameworks, no magic, and no background orchestration.

## Why simplicity is preferred
Simple, explicit code is easier for autonomous agents to modify safely. It reduces hidden behavior, lowers debugging cost, and makes failures obvious.

## Schema evolution
- Schema changes must be versioned (e.g., `v1`, `v2` models) and preserved when possible.
- Backward compatibility is preferred; if breaking changes are required, document them in the importer and update fixtures/tests.
- Validation rules should be explicit and tested with realistic fixtures.

## Testing philosophy
- Tests must run the full ingestion flow from file read to load.
- Fixtures should represent real-world data, including edge cases.
- Tests should fail clearly when schema or data changes.
- Prefer correctness over performance; tests can be slower if they provide stronger guarantees.
