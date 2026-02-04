from __future__ import annotations

from typing import Iterable, TypeVar

from pydantic import BaseModel, ValidationError

from ingestion.errors import IngestionValidationError

ModelT = TypeVar("ModelT", bound=BaseModel)


def validate_rows(rows: Iterable[dict], model_cls: type[ModelT]) -> list[ModelT]:
    validated: list[ModelT] = []
    errors: list[dict] = []

    for index, row in enumerate(rows):
        try:
            validated.append(model_cls.model_validate(row))
        except ValidationError as exc:
            errors.append({"row": index, "errors": exc.errors()})

    if errors:
        raise IngestionValidationError("Schema validation failed", details=errors)

    return validated
