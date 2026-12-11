"""Module 1: Indonesian Aquaculture, Fisheries & Commons Regulatory Observatory."""

from __future__ import annotations

from typing import Any

REQUIRED_LEGAL_FIELDS = {
    "legal_reference_id",
    "instrument_title",
    "instrument_number_year",
    "issuing_institution",
    "legal_status",
    "effective_date",
    "official_source_url",
    "date_accessed",
}


def validate_regulatory_instrument(record: dict[str, Any]) -> tuple[bool, list[str]]:
    errors: list[str] = []
    missing = [f for f in REQUIRED_LEGAL_FIELDS if not record.get(f)]
    if missing:
        errors.append(f"Missing required legal fields: {missing}")
    url = str(record.get("official_source_url", ""))
    if not (url.startswith("https://") and any(d in url for d in ("kkp.go.id", "bpk.go.id", "go.id"))):
        errors.append("Official source URL must be an https://*.go.id official Indonesian domain")
    if record.get("legal_status") not in {"BERLAKU", "DIUBAH_SEBAGIAN", "PROVISIONAL_LOCAL"}:
        errors.append("Invalid or unverified legal_status")
    return len(errors) == 0, errors
