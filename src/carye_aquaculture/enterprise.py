"""Module 14: Anti-Extractive Enterprise & Value-Chain Sensitivity Analysis."""

from __future__ import annotations

from typing import Any


def enterprise_sensitivity(enterprise: dict[str, Any]) -> dict[str, Any]:
    opex = float(enterprise["monthly_opex_idr"])
    rev_base = float(enterprise["monthly_revenue_base_idr"])
    rev_down = float(enterprise["monthly_revenue_downside_idr"])
    return {
        "enterprise_model": enterprise["enterprise_model"],
        "base_margin_idr": round(rev_base - opex, 2),
        "downside_margin_idr": round(rev_down - opex, 2),
        "cost_coverage_base": round(rev_base / max(1.0, opex), 3),
        "cost_coverage_downside": round(rev_down / max(1.0, opex), 3),
        "debt_free_viable": bool(enterprise.get("debt_free_viable", False)),
    }
