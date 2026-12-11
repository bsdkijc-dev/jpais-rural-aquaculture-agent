"""Module 5: Democratic Hatchery & Fingerling Quality Intelligence."""

from __future__ import annotations

from typing import Any


def assess_fingerling_batch(batch: dict[str, Any]) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if float(batch["size_uniformity_pct"]) < 75.0:
        issues.append("Low size uniformity (<75%) increases cannibalism risk")
    if float(batch["transport_mortality_pct"]) > 10.0:
        issues.append("Excessive transport mortality (>10%)")
    return len(issues) == 0, issues
