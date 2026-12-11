"""Module 8: Feed Justice, Efficiency & Circular Alternatives."""

from __future__ import annotations


def calculate_fcr(feed_supplied_kg: float, biomass_gained_kg: float) -> float:
    if feed_supplied_kg <= 0 or biomass_gained_kg <= 0:
        raise ValueError("feed_supplied_kg and biomass_gained_kg must be positive")
    return round(feed_supplied_kg / biomass_gained_kg, 4)


def feed_cost_per_kg_fish(fcr: float, feed_cost_idr_kg: float) -> float:
    if fcr <= 0 or feed_cost_idr_kg <= 0:
        raise ValueError("fcr and feed_cost_idr_kg must be positive")
    return round(fcr * feed_cost_idr_kg, 2)


def simulate_feed_price_shock(base_feed_cost_idr_kg: float, shock_pct: float, circular_buffer_share: float = 0.0) -> float:
    effective_shock = shock_pct * (1.0 - max(0.0, min(1.0, circular_buffer_share)))
    return round(base_feed_cost_idr_kg * (1.0 + effective_shock / 100.0), 2)
