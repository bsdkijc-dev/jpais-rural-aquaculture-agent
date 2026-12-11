"""Pydantic v2 schemas for all 26 logical datasets of Micro-Agent 67."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Literal, Optional

from pydantic import BaseModel, Field

EvidenceStatus = Literal[
    "SYNTHETIC_PILOT",
    "OFFICIAL_PUBLISHED",
    "VERIFIED_FIELD",
    "MODELLED_ESTIMATE",
    "SCENARIO_ASSUMPTION",
    "INDEPENDENTLY_VALIDATED",
]

DataQualityStatus = Literal["VALIDATED_SYNTHETIC", "PROVISIONAL", "FLAGGED"]
ValidationStatus = Literal["PASSED", "BLOCKED", "PENDING_HUMAN_REVIEW"]


class BaseRecord(BaseModel):
    record_id: str
    community_id: str
    scenario_id: Optional[str] = None
    source_type: str = "SYNTHETIC_GENERATOR_V1"
    evidence_status: EvidenceStatus = "SYNTHETIC_PILOT"
    synthetic_flag: bool = True
    observation_date: str = "2026-12-11"
    geographical_scope: str = "RURAL_INDONESIA_SYNTHETIC"
    data_quality_status: DataQualityStatus = "VALIDATED_SYNTHETIC"
    validation_status: ValidationStatus = "PASSED"
    created_at: str = "2026-12-11T00:00:00Z"
    updated_at: str = "2026-12-11T00:00:00Z"


class RuralCommunity(BaseRecord):
    fictional_name: str
    agro_ecological_zone: str
    water_source_type: str
    local_living_wage_idr_month: float = Field(gt=0)
    landless_youth_share_pct: float = Field(ge=0, le=100)
    women_participation_baseline_pct: float = Field(ge=0, le=100)
    pwd_inclusion_baseline_pct: float = Field(ge=0, le=100)
    customary_commons_present: bool


class AggregateProducerSegment(BaseRecord):
    segment_code: str
    scale_tier: Literal["PEMBUDIDAYA_KECIL", "MICRO_COOPERATIVE", "LANDLESS_SERVICE_UNIT"]
    household_count: int = Field(ge=1)
    debt_exposure_pct: float = Field(ge=0, le=100)
    avg_pond_area_m2: float = Field(ge=0)
    predatory_credit_dependency: bool


class AggregateYouthSegment(BaseRecord):
    segment_code: str
    age_band: Literal["15_19", "20_24", "25_29"]
    gender_group: Literal["WOMEN", "MEN", "MIXED_INCLUSIVE"]
    pwd_included: bool
    land_ownership_status: Literal["LANDLESS", "FAMILY_SHARED", "COOPERATIVE_ACCESS"]
    youth_count: int = Field(ge=1)
    unemployment_or_underemployment_pct: float = Field(ge=0, le=100)


class AquacultureOpportunityProfile(BaseRecord):
    species_id: str
    production_system_id: str
    water_availability_score: float = Field(ge=0, le=100)
    local_market_demand_score: float = Field(ge=0, le=100)
    structural_barrier_index: float = Field(ge=0, le=100)
    recommended_for_landless_youth: bool


class FishSpeciesProfile(BaseRecord):
    species_id: str
    scientific_name: str
    common_name_id: str
    native_status: Literal["NATIVE", "INTRODUCED_ESTABLISHED", "PROHIBITED_INVASIVE"]
    prohibited_permen_kp_19_2020: bool
    temp_min_c: float
    temp_max_c: float
    do_min_mg_l: float
    ph_min: float
    ph_max: float
    ammonia_max_mg_l: float
    cycle_days: int = Field(gt=0)
    target_fcr: float = Field(gt=0)
    local_affordability_idr_kg: float = Field(gt=0)
    invasive_risk_level: Literal["LOW", "MODERATE", "HIGH_BLOCKED"]


class ProductionSystemScenario(BaseRecord):
    production_system_id: str
    system_type: Literal[
        "EARTHEN_POND",
        "TARPAULIN_POND",
        "CONCRETE_POND",
        "CIRCULAR_TANK",
        "SMALL_RAS",
        "BIOFLOC",
        "LAWFUL_FLOATING_CAGE",
        "INTEGRATED_MINA_PADI",
    ]
    initial_capex_idr: float = Field(ge=0)
    monthly_opex_idr: float = Field(ge=0)
    water_demand_l_per_kg: float = Field(ge=0)
    electricity_kwh_month: float = Field(ge=0)
    local_repairability_score: float = Field(ge=0, le=100)
    downside_risk_level: Literal["LOW", "MODERATE", "HIGH"]


class SiteSuitabilityScenario(BaseRecord):
    production_system_id: str
    rtrw_zoning_compliant: bool
    watershed_carrying_capacity_ok: bool
    flood_buffer_m: float = Field(ge=0)
    effluent_sink_safe: bool
    suitability_verdict: Literal["SUITABLE", "CONDITIONAL", "REJECTED"]


class HatcheryFingerlingScenario(BaseRecord):
    species_id: str
    hatchery_code: str
    cpib_certified_assumed: bool
    fingerling_size_cm: float = Field(gt=0)
    size_uniformity_pct: float = Field(ge=0, le=100)
    transport_mortality_pct: float = Field(ge=0, le=100)
    unit_price_idr: float = Field(gt=0)


class StockingScenario(BaseRecord):
    species_id: str
    production_system_id: str
    stocking_density_per_m3: float = Field(gt=0)
    initial_stock_count: int = Field(gt=0)
    acclimatisation_protocol_applied: bool
    survival_rate_pct: float = Field(ge=0, le=100)
    harvest_biomass_kg: float = Field(ge=0)


class WaterQualityScenario(BaseRecord):
    species_id: str
    dissolved_oxygen_mg_l: float = Field(ge=0)
    temperature_c: float
    ph: float = Field(ge=0, le=14)
    ammonia_nh3_mg_l: float = Field(ge=0)
    nitrite_mg_l: float = Field(ge=0)
    turbidity_ntu: float = Field(ge=0)
    sampling_method: Literal["LOW_COST_FIELD_KIT", "ACCREDITED_LAB_REFERENCE"]
    threshold_breached: bool


class FishHealthBiosecurityScenario(BaseRecord):
    species_id: str
    observation_tier: Literal[
        "VISUAL_OBSERVATION",
        "PRELIMINARY_SCREENING",
        "LABORATORY_DIAGNOSIS",
        "CONFIRMED_DIAGNOSIS",
    ]
    quarantine_days: int = Field(ge=0)
    biosecurity_score: float = Field(ge=0, le=100)
    mortality_rate_pct: float = Field(ge=0, le=100)
    antibiotic_recommended: bool = False
    escalation_required: bool


class FeedFeedingScenario(BaseRecord):
    species_id: str
    feed_type: Literal["COMMERCIAL_STANDARD", "CIRCULAR_BLEND_VERIFIED", "HYBRID_LOCAL"]
    feed_supplied_kg: float = Field(gt=0)
    biomass_gained_kg: float = Field(gt=0)
    fcr: float = Field(gt=0)
    feed_cost_idr_kg: float = Field(gt=0)
    commercial_price_shock_exposure_pct: float = Field(ge=0, le=100)


class EquipmentScenario(BaseRecord):
    equipment_type: Literal[
        "VENTURI_AERATOR",
        "SOLAR_DC_PUMP",
        "GRAVITY_BIOFILTER",
        "HARVEST_NET",
        "WATER_TEST_KIT",
        "TARPAULIN_LINER",
        "PLUMBING_KIT",
    ]
    purchase_cost_idr: float = Field(ge=0)
    useful_life_months: int = Field(gt=0)
    locally_repairable: bool
    shared_cooperative_asset: bool
    youth_repair_role_viable: bool


class EffluentWasteScenario(BaseRecord):
    production_system_id: str
    sludge_kg_cycle: float = Field(ge=0)
    treatment_method: Literal["SETTLING_POND", "CONSTRUCTED_WETLAND", "COMPOST_BIO_TREATED", "UNTREATED_BLOCKED"]
    untreated_discharge_to_public_water: bool
    crop_reuse_safety_verified: bool
    waste_recovery_rate_pct: float = Field(ge=0, le=100)


class ClimateDisasterScenario(BaseRecord):
    hazard_type: Literal["FLOOD", "DROUGHT", "HEAT_STRESS", "HEAVY_RAINFALL", "POWER_FAILURE"]
    severity_tier: Literal["LOW", "MODERATE", "SEVERE"]
    estimated_stock_loss_pct: float = Field(ge=0, le=100)
    continuity_plan_active: bool
    coordinating_agent: Literal["AGENT_24", "AGENT_61", "AGENT_62"]


class InlandFisheriesGovernanceScenario(BaseRecord):
    waterbody_type: Literal["RIVER", "LAKE", "RESERVOIR", "LAWFUL_IRRIGATION_CHANNEL", "SWAMP_COMMONS"]
    customary_hak_ulayat_recognized: bool
    permitted_gear_only: bool
    protected_species_present: bool
    capture_vs_aquaculture_distinguished: bool
    commons_enclosure_risk: Literal["NONE", "LOW", "HIGH_BLOCKED"]


class FoodSafetyScenario(BaseRecord):
    harvest_hygiene_compliant: bool
    ice_cold_chain_available: bool
    contamination_risk_level: Literal["LOW", "MODERATE", "HIGH_BLOCKED"]
    traceability_log_maintained: bool
    coordinating_agent: Literal["AGENT_56", "AGENT_57"]


class AquacultureEnterpriseScenario(BaseRecord):
    enterprise_model: str
    initial_capex_idr: float = Field(ge=0)
    monthly_opex_idr: float = Field(ge=0)
    monthly_revenue_base_idr: float = Field(ge=0)
    monthly_revenue_downside_idr: float = Field(ge=0)
    labour_hours_month: float = Field(gt=0)
    breakeven_units_month: float = Field(ge=0)
    debt_free_viable: bool
    cooperative_owned: bool


class YouthAquacultureEmploymentProfile(BaseRecord):
    occupation_role: str
    employment_category: Literal["PAID_EMPLOYMENT", "COOPERATIVE_SERVICE", "APPRENTICESHIP_PAID"]
    requires_land_ownership: bool
    paying_employer_or_customer: str
    monthly_wage_idr: float = Field(gt=0)
    living_wage_ratio: float = Field(gt=0)
    training_duration_weeks: int = Field(ge=1)
    osh_protection_verified: bool
    accessible_to_women: bool
    accessible_to_pwd: bool


class CooperativeInfrastructureScenario(BaseRecord):
    asset_type: Literal[
        "COMMUNITY_HATCHERY",
        "SHARED_WATER_LAB_KIT",
        "SHARED_PUMP_AERATOR_POOL",
        "REPAIR_WORKSHOP",
        "COLLECTIVE_FEED_STORE",
        "SHARED_HARVEST_COLD_BOX",
    ]
    coordinating_agent: Literal["AGENT_31", "AGENT_53", "AGENT_60"]
    capex_per_member_idr: float = Field(ge=0)
    cost_reduction_vs_individual_pct: float = Field(ge=0, le=100)
    democratic_governance_rules: bool


class MarketCustomerScenario(BaseRecord):
    channel_type: Literal["DIRECT_VILLAGE_CONSUMER", "LOCAL_WET_MARKET", "COOPERATIVE_AGGREGATOR", "INSTITUTIONAL_SCHOOL_CANTEEN"]
    smallholder_retail_share_pct: float = Field(ge=0, le=100)
    middleman_layers: int = Field(ge=0)
    local_consumer_price_idr_kg: float = Field(gt=0)
    repeat_purchase_rate_pct: float = Field(ge=0, le=100)


class RegulatoryInstrument(BaseRecord):
    legal_reference_id: str
    instrument_title: str
    instrument_number_year: str
    issuing_institution: str
    legal_status: Literal["BERLAKU", "DIUBAH_SEBAGIAN", "PROVISIONAL_LOCAL"]
    effective_date: str
    official_source_url: str
    date_accessed: str = "2026-12-11"


class RegulatoryProvision(BaseRecord):
    legal_reference_id: str
    provision_article: str
    domain_tag: str
    small_scale_exemption_or_relevance: str
    compliance_implication: str


class EvidenceRecord(BaseRecord):
    legal_reference_id: Optional[str] = None
    species_id: Optional[str] = None
    domain: str
    claim_summary: str
    provenance_class: Literal["OFFICIAL_PUBLISHED", "SYNTHETIC_PILOT", "MODELLED_ESTIMATE"]


class PolicyIntervention(BaseRecord):
    policy_scenario_code: Literal["SCENARIO_A", "SCENARIO_B", "SCENARIO_C", "SCENARIO_D", "SCENARIO_E", "SCENARIO_F", "SCENARIO_G", "SCENARIO_H"]
    scenario_name: str
    target_population: str
    projected_youth_jobs_delta: int
    projected_income_delta_pct: float
    projected_water_efficiency_delta_pct: float
    projected_survival_delta_pct: float
    is_causal_evaluation: bool = False


class EvaluationIndicator(BaseRecord):
    indicator_code: str
    indicator_domain: Literal["LABOUR_INCLUSION", "PRODUCTION_RESILIENCE", "ECOLOGICAL_COMMONS", "HOUSEHOLD_NUTRITION", "COOPERATIVE_VIABILITY"]
    baseline_value: float
    target_value: float
    unit: str


SCHEMA_REGISTRY: dict[str, tuple[type[BaseModel], int]] = {
    "rural_communities": (RuralCommunity, 12),
    "aggregate_producer_segments": (AggregateProducerSegment, 600),
    "aggregate_youth_segments": (AggregateYouthSegment, 600),
    "aquaculture_opportunity_profiles": (AquacultureOpportunityProfile, 200),
    "fish_species_profiles": (FishSpeciesProfile, 250),
    "production_system_scenarios": (ProductionSystemScenario, 200),
    "site_suitability_scenarios": (SiteSuitabilityScenario, 200),
    "hatchery_fingerling_scenarios": (HatcheryFingerlingScenario, 200),
    "stocking_scenarios": (StockingScenario, 250),
    "water_quality_scenarios": (WaterQualityScenario, 250),
    "fish_health_biosecurity_scenarios": (FishHealthBiosecurityScenario, 200),
    "feed_feeding_scenarios": (FeedFeedingScenario, 200),
    "equipment_scenarios": (EquipmentScenario, 200),
    "effluent_waste_scenarios": (EffluentWasteScenario, 150),
    "climate_disaster_scenarios": (ClimateDisasterScenario, 200),
    "inland_fisheries_governance_scenarios": (InlandFisheriesGovernanceScenario, 150),
    "food_safety_scenarios": (FoodSafetyScenario, 200),
    "aquaculture_enterprise_scenarios": (AquacultureEnterpriseScenario, 250),
    "youth_aquaculture_employment_profiles": (YouthAquacultureEmploymentProfile, 400),
    "cooperative_infrastructure_scenarios": (CooperativeInfrastructureScenario, 200),
    "market_customer_scenarios": (MarketCustomerScenario, 200),
    "regulatory_instruments": (RegulatoryInstrument, 150),
    "regulatory_provisions": (RegulatoryProvision, 300),
    "evidence_records": (EvidenceRecord, 300),
    "policy_interventions": (PolicyIntervention, 200),
    "evaluation_indicators": (EvaluationIndicator, 150),
}


def export_json_schemas(output_dir: Path) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for name, (model_cls, _) in SCHEMA_REGISTRY.items():
        path = output_dir / f"{name}.schema.json"
        path.write_text(json.dumps(model_cls.model_json_schema(), indent=2), encoding="utf-8")
        written.append(path)
    return written
