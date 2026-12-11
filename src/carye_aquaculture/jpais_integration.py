"""JPAIS Cross-Agent Integration Contracts (Agents 21, 23, 24, 31, 53, 55-66)."""

from __future__ import annotations

AGENT_CONTRACTS = {
    "AGENT_21": {"scope": "Agricultural and food value-chain coordination", "exchange": "market_customer_scenarios"},
    "AGENT_23": {"scope": "Community water security", "exchange": "water_quality_scenarios"},
    "AGENT_24": {"scope": "Disaster risk and livelihood continuity", "exchange": "climate_disaster_scenarios"},
    "AGENT_31": {"scope": "Shared infrastructure and cooperative models", "exchange": "cooperative_infrastructure_scenarios"},
    "AGENT_53": {"scope": "Youth apprenticeship and enterprise transition", "exchange": "youth_aquaculture_employment_profiles"},
    "AGENT_55": {"scope": "Water, sanitation and wastewater safeguards", "exchange": "effluent_waste_scenarios"},
    "AGENT_56": {"scope": "Cold chain and fish logistics", "exchange": "food_safety_scenarios"},
    "AGENT_57": {"scope": "Fish processing and preservation interface", "exchange": "food_safety_scenarios"},
    "AGENT_58": {"scope": "Equipment and technical service interface", "exchange": "equipment_scenarios"},
    "AGENT_59": {"scope": "Market access and direct-to-buyer interface", "exchange": "market_customer_scenarios"},
    "AGENT_60": {"scope": "Cooperative finance and working capital", "exchange": "aquaculture_enterprise_scenarios"},
    "AGENT_61": {"scope": "Insurance and climate risk", "exchange": "climate_disaster_scenarios"},
    "AGENT_62": {"scope": "Climate intelligence and early warning", "exchange": "climate_disaster_scenarios"},
    "AGENT_63": {"scope": "Soil and land-management interface", "exchange": "effluent_waste_scenarios"},
    "AGENT_64": {"scope": "Seed-system and biodiversity coordination", "exchange": "hatchery_fingerling_scenarios"},
    "AGENT_65": {"scope": "Aquatic biodiversity and ecosystem-service coordination", "exchange": "fish_species_profiles"},
    "AGENT_66": {"scope": "Agroforestry and landscape-water interface", "exchange": "site_suitability_scenarios"},
}


def validate_cross_agent_contract(agent_id: str) -> bool:
    return agent_id in AGENT_CONTRACTS and bool(AGENT_CONTRACTS[agent_id]["exchange"])
