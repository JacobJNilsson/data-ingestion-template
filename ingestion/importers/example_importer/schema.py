from __future__ import annotations

from datetime import date

from pydantic import BaseModel, Field, field_validator

SCHEMA_VERSION = "v1"


class ExampleRowV1(BaseModel):
    record_id: int = Field(..., ge=1)
    name: str = Field(..., min_length=1)
    amount: float = Field(..., ge=0)
    currency: str = Field(..., min_length=3, max_length=3)
    event_date: date

    @field_validator("name")
    @classmethod
    def name_not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("name cannot be blank")
        return value

    @field_validator("currency")
    @classmethod
    def currency_uppercase(cls, value: str) -> str:
        if value != value.upper():
            raise ValueError("currency must be uppercase")
        return value


class ExampleRecordV1(BaseModel):
    record_id: int
    name: str
    normalized_name: str
    amount: float
    amount_cents: int
    currency: str
    event_date: date
