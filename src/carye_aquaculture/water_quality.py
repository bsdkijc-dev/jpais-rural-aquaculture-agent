"""Module 7: Youth-Led Water-Quality Monitoring & Stewardship."""

from __future__ import annotations

from typing import Any

UNITS = {
    "dissolved_oxygen_mg_l": "mg/L",
    "temperature_c": "C",
    "ph": "pH",
    "ammonia_nh3_mg_l": "mg/L",
    "nitrite_mg_l": "mg/L",
    "turbidity_ntu": "NTU",
}


def evaluate_water_quality(sample: dict[str, Any], do_min: float = 3.0, ph_min: float = 6.0, ph_max: float = 8.5, ammonia_max: float = 0.05) -> tuple[bool, list[str]]:
    alerts: list[str] = []
    if float(sample["dissolved_oxygen_mg_l"]) < do_min:
        alerts.append(f"Low dissolved oxygen ({sample['dissolved_oxygen_mg_l']} mg/L < {do_min} mg/L)")
    ph = float(sample["ph"])
    if ph < ph_min or ph > ph_max:
        alerts.append(f"pH out of range ({ph} outside {ph_min}-{ph_max})")
    if float(sample["ammonia_nh3_mg_l"]) > ammonia_max:
        alerts.append(f"Elevated NH3 ({sample['ammonia_nh3_mg_l']} mg/L > {ammonia_max} mg/L)")
    if sample.get("sampling_method") not in {"LOW_COST_FIELD_KIT", "ACCREDITED_LAB_REFERENCE"}:
        alerts.append("Missing verified sampling_method provenance")
    return len(alerts) == 0, alerts
