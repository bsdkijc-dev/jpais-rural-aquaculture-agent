"""Module 6: Preventive Fish Health & Biosecurity Commons."""

from __future__ import annotations

from typing import Any

VALID_DIAGNOSIS_TIERS = {
    "VISUAL_OBSERVATION",
    "PRELIMINARY_SCREENING",
    "LABORATORY_DIAGNOSIS",
    "CONFIRMED_DIAGNOSIS",
}


def validate_biosecurity_record(record: dict[str, Any]) -> tuple[bool, list[str]]:
    errors: list[str] = []
    tier = record.get("observation_tier")
    if tier not in VALID_DIAGNOSIS_TIERS:
        errors.append(f"Invalid observation_tier: {tier}")
    if record.get("antibiotic_recommended") and tier != "CONFIRMED_DIAGNOSIS":
        errors.append("BLOCKED: Antibiotic recommendation prohibited without CONFIRMED_DIAGNOSIS")
    if float(record.get("mortality_rate_pct", 0.0)) > 15.0 and not record.get("escalation_required"):
        errors.append("BLOCKED: Mortality > 15% must trigger veterinary/aquatic health escalation")
    if int(record.get("quarantine_days", 0)) < 7:
        errors.append("Minimum 7-day new-stock quarantine required for preventive biosecurity")
    return len(errors) == 0, errors
