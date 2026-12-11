"""Module 19: Aquatic Ecosystem & Intergenerational Justice Thresholds."""

from __future__ import annotations

from typing import Any


def check_environmental_red_lines(site: dict[str, Any], effluent: dict[str, Any] | None = None) -> tuple[bool, list[str]]:
    blocks: list[str] = []
    if not site.get("rtrw_zoning_compliant", False):
        blocks.append("BLOCKED: Non-compliant with RTRW spatial zoning")
    if not site.get("watershed_carrying_capacity_ok", False):
        blocks.append("BLOCKED: Exceeds watershed carrying capacity")
    if not site.get("effluent_sink_safe", False):
        blocks.append("BLOCKED: Unsafe effluent sink / downstream risk")
    if effluent is not None:
        if effluent.get("untreated_discharge_to_public_water", False):
            blocks.append("BLOCKED: Untreated wastewater discharge to public water prohibited")
        if effluent.get("treatment_method") == "UNTREATED_BLOCKED":
            blocks.append("BLOCKED: Treatment method UNTREATED_BLOCKED")
    return len(blocks) == 0, blocks
