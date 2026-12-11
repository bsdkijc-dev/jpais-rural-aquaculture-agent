"""Module 4: Low-Capex, Debt-Free System Design & Stocking Validation."""

from __future__ import annotations

from typing import Any


def evaluate_production_system(system: dict[str, Any], max_capex_idr: float = 6500000.0) -> tuple[bool, str]:
    capex = float(system["initial_capex_idr"])
    repairability = float(system["local_repairability_score"])
    if capex > max_capex_idr:
        return False, f"HIGH_CAPEX_BARRIER: {capex:.0f} IDR exceeds debt-free smallholder threshold"
    if repairability < 70.0:
        return False, f"LOW_REPAIRABILITY: score {repairability} < 70.0"
    return True, "DEBT_FREE_ELIGIBLE"


def validate_stocking_density(species_id: str, density_per_m3: float) -> tuple[bool, str]:
    limits = {
        "SP-CLARIAS-GARIEPINUS": 120.0,
        "SP-OREOCHROMIS-NILOTICUS": 40.0,
        "SP-OSPHRONEMUS-GORAMY": 25.0,
        "SP-CYPRINUS-CARPIO": 30.0,
        "SP-PANGASIANODON-HYPOPHTHALMUS": 45.0,
    }
    cap = limits.get(species_id, 40.0)
    if density_per_m3 > cap:
        return False, f"BLOCKED: density {density_per_m3}/m3 exceeds safe cap {cap}/m3 for {species_id}"
    return True, "SAFE_DENSITY"
