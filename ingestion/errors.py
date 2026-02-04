from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class IngestionError(Exception):
    message: str
    details: Any | None = None

    def __str__(self) -> str:  # pragma: no cover - trivial formatting
        if self.details is None:
            return self.message
        return f"{self.message}: {self.details}"


@dataclass
class IngestionIOError(IngestionError):
    """Raised when reading input data fails."""


@dataclass
class IngestionValidationError(IngestionError):
    """Raised when schema validation fails."""
