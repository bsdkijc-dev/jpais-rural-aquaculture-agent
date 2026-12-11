"""Module 2: Local Opportunity & Structural Barrier Intelligence."""

from __future__ import annotations

from typing import Any


def score_opportunity(profile: dict[str, Any]) -> dict[str, Any]:
    water = float(profile["water_availability_score"])
    demand = float(profile["local_market_demand_score"])
    barrier = float(profile["structural_barrier_index"])
    net_score = round((0.45 * water + 0.35 * demand) - (0.20 * barrier), 2)
    return {
        "record_id": profile["record_id"],
        "community_id": profile["community_id"],
        "net_opportunity_score": net_score,
        "recommended_for_landless_youth": bool(profile.get("recommended_for_landless_youth", False)),
    }
