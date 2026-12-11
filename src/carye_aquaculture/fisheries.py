"""Module 12: Commons-Based Inland Fisheries Governance."""

from __future__ import annotations

from typing import Any


def check_inland_commons_safeguard(record: dict[str, Any]) -> tuple[bool, list[str]]:
    blocks: list[str] = []
    if not record.get("permitted_gear_only", False):
        blocks.append("BLOCKED: Illegal or destructive fishing gear detected")
    if record.get("commons_enclosure_risk") == "HIGH_BLOCKED":
        blocks.append("BLOCKED: Enclosure of community fishing commons prohibited")
    if not record.get("capture_vs_aquaculture_distinguished", False):
        blocks.append("BLOCKED: Must distinguish capture fisheries from aquaculture")
    return len(blocks) == 0, blocks
