"""Pre-aggregation privacy & public-export boundary partition."""

from __future__ import annotations

from dataclasses import dataclass

from tech_radar.models import RawRecord, SourceResult


@dataclass(frozen=True)
class PrivacyPartition:
    public_records: list[RawRecord]
    local_only_records: list[RawRecord]
    dropped_private_count: int


def partition_by_privacy(results: list[SourceResult]) -> PrivacyPartition:
    """Drop private items completely and isolate export-restricted items before aggregation."""
    public_records: list[RawRecord] = []
    local_only_records: list[RawRecord] = []
    dropped_private = 0

    for res in results:
        for rec in res.records:
            if rec.is_private:
                dropped_private += 1
                continue
            if rec.export_restricted:
                local_only_records.append(rec)
                continue
            public_records.append(rec)

    return PrivacyPartition(
        public_records=public_records,
        local_only_records=local_only_records,
        dropped_private_count=dropped_private,
    )
