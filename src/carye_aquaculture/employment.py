"""Module 15 & 16: Dignified Youth Paid Employment & Inclusion Validation."""

from __future__ import annotations

from typing import Any


def validate_youth_employment(profile: dict[str, Any]) -> tuple[bool, list[str]]:
    blocks: list[str] = []
    if profile.get("requires_land_ownership", False):
        blocks.append("WARN_OR_BLOCK: Service role should not require land ownership")
    if not profile.get("paying_employer_or_customer"):
        blocks.append("BLOCKED: Paid role lacks paying employer or customer")
    if float(profile.get("living_wage_ratio", 0.0)) < 1.0:
        blocks.append("BLOCKED: Wage below local living-wage benchmark")
    if not profile.get("osh_protection_verified", False):
        blocks.append("BLOCKED: Missing OSH protection verification")
    return len(blocks) == 0, blocks
