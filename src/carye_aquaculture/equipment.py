"""Module 9: Open-Hardware, Repairable Equipment & Technical Services."""

from __future__ import annotations

from typing import Any


def annualized_equipment_cost_idr(eq: dict[str, Any]) -> float:
    cost = float(eq["purchase_cost_idr"])
    months = int(eq["useful_life_months"])
    return round((cost / max(1, months)) * 12.0, 2)
