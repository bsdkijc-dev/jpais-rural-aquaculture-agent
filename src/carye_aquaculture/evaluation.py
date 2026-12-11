"""Module 20: Distributional Policy Simulation & Privacy/Synthetic Governance."""

from __future__ import annotations

import re
from typing import Any

PII_PATTERNS = [
    re.compile(r"\b\d{16}\b"),  # Indonesian NIK pattern
    re.compile(r"\b08\d{8,11}\b"),  # Indonesian mobile phone pattern
    re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
]


def check_privacy_and_synthetic_separation(record: dict[str, Any]) -> tuple[bool, list[str]]:
    errors: list[str] = []
    if record.get("evidence_status") == "SYNTHETIC_PILOT" and not record.get("synthetic_flag", False):
        errors.append("BLOCKED: SYNTHETIC_PILOT record must have synthetic_flag=True")
    text_blob = " ".join(str(v) for v in record.values() if v is not None)
    for pat in PII_PATTERNS:
        if pat.search(text_blob):
            errors.append(f"BLOCKED: Potential PII pattern detected ({pat.pattern})")
    return len(errors) == 0, errors


def summarize_policy_scenarios(interventions: list[dict[str, Any]]) -> dict[str, dict[str, float]]:
    grouped: dict[str, list[dict[str, Any]]] = {}
    for row in interventions:
        grouped.setdefault(row["policy_scenario_code"], []).append(row)
    summary: dict[str, dict[str, float]] = {}
    for code, rows in sorted(grouped.items()):
        n = len(rows)
        summary[code] = {
            "records": float(n),
            "avg_jobs_delta": round(sum(r["projected_youth_jobs_delta"] for r in rows) / n, 2),
            "avg_income_delta_pct": round(sum(r["projected_income_delta_pct"] for r in rows) / n, 2),
            "avg_water_eff_delta_pct": round(sum(r["projected_water_efficiency_delta_pct"] for r in rows) / n, 2),
            "avg_survival_delta_pct": round(sum(r["projected_survival_delta_pct"] for r in rows) / n, 2),
        }
    return summary
