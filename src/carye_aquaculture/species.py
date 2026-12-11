"""Module 3: Fish Species & Ecological-Social Suitability Intelligence."""

from __future__ import annotations

from typing import Any

PROHIBITED_SPECIES_PERMEN_KP_19_2020 = {
    "Arapaima gigas",
    "Arapaima leptosoma",
    "Amphilophus citrinellus",
    "Amphilophus labiatus",
    "Cichlasoma trimaculatum",
    "Cichla ocellaris",
    "Channa argus",
    "Channa marulius",
    "Hydrocynus vittatus",
    "Hydrocynus goliath",
    "Parachromis managuensis",
}


def check_species_safeguard(species_record: dict[str, Any]) -> tuple[bool, str]:
    sci_name = str(species_record.get("scientific_name", "")).strip()
    if sci_name in PROHIBITED_SPECIES_PERMEN_KP_19_2020 or species_record.get("prohibited_permen_kp_19_2020"):
        return False, f"BLOCKED: {sci_name} is prohibited under Permen KP 19/2020"
    if species_record.get("native_status") == "PROHIBITED_INVASIVE":
        return False, f"BLOCKED: {sci_name} classified as PROHIBITED_INVASIVE"
    if species_record.get("invasive_risk_level") == "HIGH_BLOCKED":
        return False, f"BLOCKED: {sci_name} has HIGH_BLOCKED invasive risk"
    return True, "ALLOWED"
