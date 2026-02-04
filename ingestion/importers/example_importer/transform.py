from __future__ import annotations

from typing import Iterable

from ingestion.importers.example_importer.schema import ExampleRecordV1, ExampleRowV1


def transform_rows(rows: Iterable[ExampleRowV1]) -> list[ExampleRecordV1]:
    records: list[ExampleRecordV1] = []

    for row in rows:
        records.append(
            ExampleRecordV1(
                record_id=row.record_id,
                name=row.name,
                normalized_name=row.name.strip().lower(),
                amount=row.amount,
                amount_cents=int(round(row.amount * 100)),
                currency=row.currency,
                event_date=row.event_date,
            )
        )

    return records
