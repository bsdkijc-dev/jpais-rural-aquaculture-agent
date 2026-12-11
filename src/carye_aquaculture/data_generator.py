"""Deterministic synthetic data generator for Micro-Agent 67 (5,862 records across 26 schemas)."""

from __future__ import annotations

import csv
import random
import sqlite3
from pathlib import Path
from typing import Any

import duckdb
import pandas as pd

from carye_aquaculture.schemas import SCHEMA_REGISTRY

FICTIONAL_COMMUNITIES = [
    ("COM-01", "Desa Tirta Harapan (Fictional)", "LOWLAND_IRRIGATED", "IRRIGATION_CANAL", 2350000),
    ("COM-02", "Desa Muara Lestari (Fictional)", "RIVERINE_FLOODPLAIN", "RIVER_SIDE_CHANNEL", 2450000),
    ("COM-03", "Desa Danau Sejahtera (Fictional)", "LAKE_WATERSHED", "SPRING_FED_CREEK", 2300000),
    ("COM-04", "Desa Rawa Makmur (Fictional)", "PEAT_SWAMP_MARGIN", "SWAMP_COMMONS", 2600000),
    ("COM-05", "Desa Lembah Air (Fictional)", "UPLAND_SPRING", "GRAVITY_SPRING", 2200000),
    ("COM-06", "Desa Pesisir Tawar (Fictional)", "PERI_URBAN_DELTA", "WELL_AND_RAINWATER", 2950000),
    ("COM-07", "Desa Sawah Mina (Fictional)", "TERRACED_PADDY", "LAWFUL_IRRIGATION_CHANNEL", 2250000),
    ("COM-08", "Desa Hulu Jernih (Fictional)", "FOREST_BUFFER_STREAM", "MOUNTAIN_TRIBUTARY", 2400000),
    ("COM-09", "Desa Waduk Bersama (Fictional)", "RESERVOIR_SHORE", "RESERVOIR_INTAKE", 2500000),
    ("COM-10", "Desa Kering Tangguh (Fictional)", "SEMI_ARID_UPLAND", "RAINWATER_HARVEST_TANK", 2150000),
    ("COM-11", "Desa Kampung Ikan (Fictional)", "PERI_URBAN_VILLAGE", "SHARED_COMMUNITY_BOREHOLE", 2850000),
    ("COM-12", "Desa Adat Sungai (Fictional)", "CUSTOMARY_RIVER_COMMONS", "CUSTOMARY_RIVER", 2550000),
]

SPECIES_POOL = [
    ("SP-CLARIAS-GARIEPINUS", "Clarias gariepinus", "Lele Sangkuriang", "INTRODUCED_ESTABLISHED", 24.0, 32.0, 3.0, 6.5, 8.5, 0.05, 90, 1.15, 22000),
    ("SP-OREOCHROMIS-NILOTICUS", "Oreochromis niloticus", "Ikan Nila", "INTRODUCED_ESTABLISHED", 25.0, 32.0, 4.0, 6.5, 8.5, 0.03, 130, 1.35, 28000),
    ("SP-OSPHRONEMUS-GORAMY", "Osphronemus goramy", "Ikan Gurame", "NATIVE", 24.0, 30.0, 4.0, 6.5, 8.0, 0.02, 240, 1.65, 45000),
    ("SP-CYPRINUS-CARPIO", "Cyprinus carpio", "Ikan Mas", "INTRODUCED_ESTABLISHED", 22.0, 30.0, 4.5, 6.5, 8.2, 0.02, 140, 1.50, 32000),
    ("SP-PANGASIANODON-HYPOPHTHALMUS", "Pangasianodon hypophthalmus", "Ikan Patin Siam", "INTRODUCED_ESTABLISHED", 25.0, 32.0, 3.5, 6.5, 8.5, 0.04, 175, 1.45, 24000),
    ("SP-BARBONYMUS-SCHWANENFELDII", "Barbonymus schwanenfeldii", "Ikan Lampam", "NATIVE", 24.0, 30.0, 4.5, 6.5, 7.8, 0.02, 170, 1.55, 29000),
    ("SP-ANABAS-TESTUDINEUS", "Anabas testudineus", "Ikan Betok", "NATIVE", 25.0, 32.0, 2.5, 5.5, 7.8, 0.05, 165, 1.60, 30000),
    ("SP-TRICHOPODUS-PECTORALIS", "Trichopodus pectoralis", "Ikan Sepat Siam", "INTRODUCED_ESTABLISHED", 25.0, 31.0, 2.8, 6.0, 8.0, 0.04, 155, 1.50, 25000),
]

SYSTEM_TYPES = [
    ("SYS-EARTHEN", "EARTHEN_POND", 4500000, 1200000, 3200, 25, 92, "LOW"),
    ("SYS-TARP", "TARPAULIN_POND", 3200000, 1100000, 1800, 45, 95, "LOW"),
    ("SYS-CONCRETE", "CONCRETE_POND", 8500000, 1300000, 2100, 50, 85, "MODERATE"),
    ("SYS-TANK", "CIRCULAR_TANK", 5000000, 1250000, 1500, 65, 90, "LOW"),
    ("SYS-RAS", "SMALL_RAS", 14500000, 2400000, 650, 210, 58, "HIGH"),
    ("SYS-BIOFLOC", "BIOFLOC", 7200000, 1750000, 900, 160, 68, "MODERATE"),
    ("SYS-CAGE", "LAWFUL_FLOATING_CAGE", 6000000, 1400000, 0, 15, 82, "MODERATE"),
    ("SYS-MINAPADI", "INTEGRATED_MINA_PADI", 2800000, 850000, 1200, 10, 96, "LOW"),
]

ENTERPRISE_MODELS = [
    "Community Fingerling Distribution",
    "Small-Scale Hatchery Assistance",
    "Pond Construction and Maintenance",
    "Youth Water-Quality Monitoring Service",
    "Fish-Health Recordkeeping Service",
    "Open-Hardware Equipment Repair",
    "Aerator Maintenance Service",
    "Affordable Circular Feed Distribution",
    "Hygienic Harvesting Crew",
    "Post-Harvest Handling and Ice Logistics",
    "Pond Sludge and Compost Management",
    "Community Technical Support Desk",
    "Small-Scale Debt-Free Fish Farming",
    "Inland Fisheries Commons Monitoring",
    "Cooperative Aquaculture Administration",
]

YOUTH_ROLES = [
    "Hatchery Assistant",
    "Fingerling Production Assistant",
    "Pond Technician",
    "Aquaculture Production Assistant",
    "Water-Quality Monitoring Assistant",
    "Fish-Health Documentation Assistant",
    "Feed Management Assistant",
    "Pond Maintenance Technician",
    "Aerator and Pump Repair Assistant",
    "Harvesting Worker",
    "Post-Harvest Handling Assistant",
    "Cooperative Administrator",
    "Inland Fisheries Monitoring Assistant",
    "Aquaculture Data Assistant",
    "Market Coordination Assistant",
]

OFFICIAL_INSTRUMENTS = [
    ("LAW-UU-31-2004", "Undang-Undang Nomor 31 Tahun 2004 tentang Perikanan", "UU 31/2004", "Pemerintah RI & DPR RI", "DIUBAH_SEBAGIAN", "2004-10-06", "https://jdih.kkp.go.id/Homedev/DetailPeraturan/3"),
    ("LAW-UU-45-2009", "Undang-Undang Nomor 45 Tahun 2009 tentang Perubahan atas UU 31/2004", "UU 45/2009", "Pemerintah RI & DPR RI", "BERLAKU", "2009-10-29", "https://peraturan.bpk.go.id/Download/28119/UU%20Nomor%2045%20Tahun%202009.pdf"),
    ("LAW-UU-07-2016", "Undang-Undang Nomor 7 Tahun 2016 tentang Perlindungan dan Pemberdayaan Nelayan, Pembudi Daya Ikan, dan Petambak Garam", "UU 7/2016", "Pemerintah RI & DPR RI", "DIUBAH_SEBAGIAN", "2016-04-14", "https://peraturan.bpk.go.id/Details/37237/uu-no-7-tahun-2016"),
    ("LAW-PP-28-2017", "Peraturan Pemerintah Nomor 28 Tahun 2017 tentang Pembudidayaan Ikan", "PP 28/2017", "Pemerintah RI", "BERLAKU", "2017-07-24", "https://jdih.kkp.go.id/Homedev/DetailPeraturan/41"),
    ("LAW-PP-27-2021", "Peraturan Pemerintah Nomor 27 Tahun 2021 tentang Penyelenggaraan Bidang Kelautan dan Perikanan", "PP 27/2021", "Pemerintah RI", "DIUBAH_SEBAGIAN", "2021-02-02", "https://peraturan.bpk.go.id/Details/161858/pp-no-27-tahun-2021"),
    ("LAW-PERMEN-19-2020", "Permen KP Nomor 19/PERMEN-KP/2020 tentang Larangan Jenis Ikan Membahayakan dan/atau Merugikan", "Permen KP 19/2020", "Kementerian Kelautan dan Perikanan", "BERLAKU", "2020-07-24", "https://peraturan.bpk.go.id/Details/159377/permen-kkp-no-19permen-kp2020-tahun-2020"),
    ("LAW-PERMEN-15-2026", "Permen KP Nomor 15 Tahun 2026 tentang Standar Kegiatan Usaha PBBR Sektor Kelautan dan Perikanan", "Permen KP 15/2026", "Kementerian Kelautan dan Perikanan", "BERLAKU", "2026-10-12", "https://jdih.kkp.go.id/peraturan/2026permenkp015.pdf"),
    ("LAW-BSN-14-2019", "Peraturan BSN Nomor 14 Tahun 2019 (IndoGAP CPIB dan CBIB SNI 8228.4)", "Peraturan BSN 14/2019", "Badan Standardisasi Nasional", "BERLAKU", "2019-10-01", "https://peraturan.bpk.go.id/Download/164141/Peraturan%20BSN%2014%20Tahun%202019.pdf"),
    ("LAW-UU-17-2019", "Undang-Undang Nomor 17 Tahun 2019 tentang Sumber Daya Air", "UU 17/2019", "Pemerintah RI & DPR RI", "BERLAKU", "2019-10-16", "https://peraturan.bpk.go.id/"),
    ("LAW-PP-22-2021", "Peraturan Pemerintah Nomor 22 Tahun 2021 tentang Penyelenggaraan Perlindungan dan Pengelolaan Lingkungan Hidup", "PP 22/2021", "Pemerintah RI", "BERLAKU", "2021-02-02", "https://peraturan.bpk.go.id/"),
]

POLICY_SCENARIOS = [
    ("SCENARIO_A", "Affordable Community Fish Farming", "Landless & smallholder rural households", 18, 22.5, 18.0, 11.0),
    ("SCENARIO_B", "Youth Aquaculture Technical Services", "Landless rural youth & women technicians", 42, 31.0, 14.0, 9.5),
    ("SCENARIO_C", "Community Hatchery Access", "Small-scale grow-out farmers & youth hatchery aides", 26, 19.0, 8.0, 16.5),
    ("SCENARIO_D", "Feed Cost Shock & Circular Buffers", "Small-scale catfish & tilapia farmers", 12, 14.5, 10.0, 6.0),
    ("SCENARIO_E", "Water Scarcity & Commons Allocation", "Drought-exposed upland & peri-urban villages", 10, 11.0, 34.0, 7.5),
    ("SCENARIO_F", "Disease Outbreak & Biosecurity Commons", "Clustered pond cooperatives", 16, 17.5, 6.0, 21.0),
    ("SCENARIO_G", "Flood and Climate Shock Continuity", "Riverine & floodplain fish farmers", 14, 15.0, 9.0, 14.0),
    ("SCENARIO_H", "Shared Community Infrastructure", "Cooperative members & landless service teams", 35, 28.0, 22.0, 12.5),
]


def _base(idx: int, prefix: str, community_id: str, scenario_id: str | None = None, evidence_status: str = "SYNTHETIC_PILOT") -> dict[str, Any]:
    return {
        "record_id": f"{prefix}-{idx:04d}",
        "community_id": community_id,
        "scenario_id": scenario_id or f"SCN-{idx:04d}",
        "source_type": "SYNTHETIC_GENERATOR_V1",
        "evidence_status": evidence_status,
        "synthetic_flag": True,
        "observation_date": "2026-12-11",
        "geographical_scope": "RURAL_INDONESIA_SYNTHETIC",
        "data_quality_status": "VALIDATED_SYNTHETIC",
        "validation_status": "PASSED",
        "created_at": "2026-12-11T00:00:00Z",
        "updated_at": "2026-12-11T00:00:00Z",
    }


def generate_all_datasets(seed: int = 672026) -> dict[str, list[dict[str, Any]]]:
    rng = random.Random(seed)
    datasets: dict[str, list[dict[str, Any]]] = {}

    def comm(i: int) -> tuple[str, str, str, str, int]:
        return FICTIONAL_COMMUNITIES[i % len(FICTIONAL_COMMUNITIES)]

    def sp(i: int):
        return SPECIES_POOL[i % len(SPECIES_POOL)]

    def sy(i: int):
        return SYSTEM_TYPES[i % len(SYSTEM_TYPES)]

    # 1. rural_communities (12)
    datasets["rural_communities"] = [
        {
            **_base(i + 1, "RC", c[0], f"SCN-COM-{i+1:02d}"),
            "fictional_name": c[1],
            "agro_ecological_zone": c[2],
            "water_source_type": c[3],
            "local_living_wage_idr_month": float(c[4]),
            "landless_youth_share_pct": round(rng.uniform(42.0, 74.0), 2),
            "women_participation_baseline_pct": round(rng.uniform(22.0, 48.0), 2),
            "pwd_inclusion_baseline_pct": round(rng.uniform(3.0, 9.5), 2),
            "customary_commons_present": i in {1, 2, 3, 7, 11},
        }
        for i, c in enumerate(FICTIONAL_COMMUNITIES)
    ]

    # 2. aggregate_producer_segments (600)
    datasets["aggregate_producer_segments"] = [
        {
            **_base(i + 1, "APS", comm(i)[0]),
            "segment_code": f"SEG-P-{i+1:04d}",
            "scale_tier": rng.choice(["PEMBUDIDAYA_KECIL", "MICRO_COOPERATIVE", "LANDLESS_SERVICE_UNIT"]),
            "household_count": rng.randint(5, 45),
            "debt_exposure_pct": round(rng.uniform(10.0, 68.0), 2),
            "avg_pond_area_m2": round(rng.uniform(18.0, 250.0), 1),
            "predatory_credit_dependency": rng.random() < 0.35,
        }
        for i in range(600)
    ]

    # 3. aggregate_youth_segments (600)
    datasets["aggregate_youth_segments"] = [
        {
            **_base(i + 1, "AYS", comm(i)[0]),
            "segment_code": f"SEG-Y-{i+1:04d}",
            "age_band": rng.choice(["15_19", "20_24", "25_29"]),
            "gender_group": rng.choice(["WOMEN", "MEN", "MIXED_INCLUSIVE"]),
            "pwd_included": (i % 6 == 0),
            "land_ownership_status": rng.choice(["LANDLESS", "FAMILY_SHARED", "COOPERATIVE_ACCESS"]),
            "youth_count": rng.randint(6, 38),
            "unemployment_or_underemployment_pct": round(rng.uniform(24.0, 62.0), 2),
        }
        for i in range(600)
    ]

    # 4. aquaculture_opportunity_profiles (200)
    datasets["aquaculture_opportunity_profiles"] = [
        {
            **_base(i + 1, "AOP", comm(i)[0]),
            "species_id": sp(i)[0],
            "production_system_id": sy(i)[0],
            "water_availability_score": round(rng.uniform(45.0, 96.0), 1),
            "local_market_demand_score": round(rng.uniform(55.0, 95.0), 1),
            "structural_barrier_index": round(rng.uniform(25.0, 82.0), 1),
            "recommended_for_landless_youth": sy(i)[2] <= 5500000,
        }
        for i in range(200)
    ]

    # 5. fish_species_profiles (250)
    datasets["fish_species_profiles"] = [
        {
            **_base(i + 1, "FSP", comm(i)[0]),
            "species_id": sp(i)[0],
            "scientific_name": sp(i)[1],
            "common_name_id": sp(i)[2],
            "native_status": sp(i)[3],
            "prohibited_permen_kp_19_2020": False,
            "temp_min_c": sp(i)[4],
            "temp_max_c": sp(i)[5],
            "do_min_mg_l": sp(i)[6],
            "ph_min": sp(i)[7],
            "ph_max": sp(i)[8],
            "ammonia_max_mg_l": sp(i)[9],
            "cycle_days": sp(i)[10] + rng.randint(-5, 10),
            "target_fcr": round(sp(i)[11] + rng.uniform(-0.08, 0.12), 2),
            "local_affordability_idr_kg": float(sp(i)[12] + rng.randint(-1500, 2500)),
            "invasive_risk_level": "LOW" if sp(i)[3] == "NATIVE" else "MODERATE",
        }
        for i in range(250)
    ]

    # 6. production_system_scenarios (200)
    datasets["production_system_scenarios"] = [
        {
            **_base(i + 1, "PSS", comm(i)[0]),
            "production_system_id": sy(i)[0],
            "system_type": sy(i)[1],
            "initial_capex_idr": float(sy(i)[2] + rng.randint(-200000, 350000)),
            "monthly_opex_idr": float(sy(i)[3] + rng.randint(-100000, 150000)),
            "water_demand_l_per_kg": float(sy(i)[4]),
            "electricity_kwh_month": float(sy(i)[5]),
            "local_repairability_score": float(sy(i)[6]),
            "downside_risk_level": sy(i)[7],
        }
        for i in range(200)
    ]

    # 7. site_suitability_scenarios (200)
    datasets["site_suitability_scenarios"] = [
        {
            **_base(i + 1, "SSS", comm(i)[0]),
            "production_system_id": sy(i)[0],
            "rtrw_zoning_compliant": (i % 15 != 0),
            "watershed_carrying_capacity_ok": (i % 12 != 0),
            "flood_buffer_m": round(rng.uniform(5.0, 60.0), 1),
            "effluent_sink_safe": (i % 10 != 0),
            "suitability_verdict": "REJECTED" if (i % 10 == 0 or i % 12 == 0 or i % 15 == 0) else ("CONDITIONAL" if i % 4 == 0 else "SUITABLE"),
        }
        for i in range(200)
    ]

    # 8. hatchery_fingerling_scenarios (200)
    datasets["hatchery_fingerling_scenarios"] = [
        {
            **_base(i + 1, "HFS", comm(i)[0]),
            "species_id": sp(i)[0],
            "hatchery_code": f"HTCH-SYN-{(i % 24) + 1:02d}",
            "cpib_certified_assumed": (i % 3 != 0),
            "fingerling_size_cm": round(rng.uniform(4.0, 8.0), 1),
            "size_uniformity_pct": round(rng.uniform(76.0, 96.0), 1),
            "transport_mortality_pct": round(rng.uniform(1.0, 9.5), 2),
            "unit_price_idr": float(rng.randint(180, 550)),
        }
        for i in range(200)
    ]

    # 9. stocking_scenarios (250)
    datasets["stocking_scenarios"] = [
        {
            **_base(i + 1, "STK", comm(i)[0]),
            "species_id": sp(i)[0],
            "production_system_id": sy(i)[0],
            "stocking_density_per_m3": float(rng.randint(25, 100) if sp(i)[0] == "SP-CLARIAS-GARIEPINUS" else (rng.randint(10, 22) if sp(i)[0] == "SP-OSPHRONEMUS-GORAMY" else rng.randint(12, 28))),
            "initial_stock_count": rng.randint(500, 3000),
            "acclimatisation_protocol_applied": True,
            "survival_rate_pct": round(rng.uniform(76.0, 94.0), 2),
            "harvest_biomass_kg": round(rng.uniform(95.0, 420.0), 2),
        }
        for i in range(250)
    ]

    # 10. water_quality_scenarios (250)
    datasets["water_quality_scenarios"] = [
        {
            **_base(i + 1, "WQS", comm(i)[0]),
            "species_id": sp(i)[0],
            "dissolved_oxygen_mg_l": round(rng.uniform(3.2, 6.8), 2),
            "temperature_c": round(rng.uniform(25.0, 30.5), 1),
            "ph": round(rng.uniform(6.6, 8.0), 2),
            "ammonia_nh3_mg_l": round(rng.uniform(0.005, 0.045), 3),
            "nitrite_mg_l": round(rng.uniform(0.01, 0.15), 3),
            "turbidity_ntu": round(rng.uniform(12.0, 45.0), 1),
            "sampling_method": "LOW_COST_FIELD_KIT" if i % 5 != 0 else "ACCREDITED_LAB_REFERENCE",
            "threshold_breached": (i % 14 == 0),
        }
        for i in range(250)
    ]

    # 11. fish_health_biosecurity_scenarios (200)
    datasets["fish_health_biosecurity_scenarios"] = [
        {
            **_base(i + 1, "FHB", comm(i)[0]),
            "species_id": sp(i)[0],
            "observation_tier": rng.choice(["VISUAL_OBSERVATION", "PRELIMINARY_SCREENING", "LABORATORY_DIAGNOSIS", "CONFIRMED_DIAGNOSIS"]),
            "quarantine_days": rng.randint(7, 14),
            "biosecurity_score": round(rng.uniform(65.0, 96.0), 1),
            "mortality_rate_pct": round(rng.uniform(1.5, 14.0), 2),
            "antibiotic_recommended": False,
            "escalation_required": (i % 9 == 0),
        }
        for i in range(200)
    ]

    # 12. feed_feeding_scenarios (200)
    datasets["feed_feeding_scenarios"] = []
    for i in range(200):
        biomass = round(rng.uniform(110.0, 380.0), 2)
        fcr = round(rng.uniform(1.05, 1.75), 2)
        feed_kg = round(biomass * fcr, 2)
        ftype = rng.choice(["COMMERCIAL_STANDARD", "CIRCULAR_BLEND_VERIFIED", "HYBRID_LOCAL"])
        datasets["feed_feeding_scenarios"].append({
            **_base(i + 1, "FFS", comm(i)[0]),
            "species_id": sp(i)[0],
            "feed_type": ftype,
            "feed_supplied_kg": feed_kg,
            "biomass_gained_kg": biomass,
            "fcr": fcr,
            "feed_cost_idr_kg": float(rng.randint(8200, 11500) if ftype != "COMMERCIAL_STANDARD" else rng.randint(12000, 14800)),
            "commercial_price_shock_exposure_pct": round(rng.uniform(15.0, 45.0) if ftype != "COMMERCIAL_STANDARD" else rng.uniform(55.0, 88.0), 1),
        })

    # 13. equipment_scenarios (200)
    eq_types = ["VENTURI_AERATOR", "SOLAR_DC_PUMP", "GRAVITY_BIOFILTER", "HARVEST_NET", "WATER_TEST_KIT", "TARPAULIN_LINER", "PLUMBING_KIT"]
    datasets["equipment_scenarios"] = [
        {
            **_base(i + 1, "EQP", comm(i)[0]),
            "equipment_type": eq_types[i % len(eq_types)],
            "purchase_cost_idr": float(rng.randint(350000, 3200000)),
            "useful_life_months": rng.randint(24, 72),
            "locally_repairable": True,
            "shared_cooperative_asset": (i % 2 == 0),
            "youth_repair_role_viable": True,
        }
        for i in range(200)
    ]

    # 14. effluent_waste_scenarios (150)
    datasets["effluent_waste_scenarios"] = [
        {
            **_base(i + 1, "EWS", comm(i)[0]),
            "production_system_id": sy(i)[0],
            "sludge_kg_cycle": round(rng.uniform(35.0, 190.0), 1),
            "treatment_method": rng.choice(["SETTLING_POND", "CONSTRUCTED_WETLAND", "COMPOST_BIO_TREATED"]),
            "untreated_discharge_to_public_water": False,
            "crop_reuse_safety_verified": (i % 3 != 0),
            "waste_recovery_rate_pct": round(rng.uniform(62.0, 92.0), 1),
        }
        for i in range(150)
    ]

    # 15. climate_disaster_scenarios (200)
    datasets["climate_disaster_scenarios"] = [
        {
            **_base(i + 1, "CDS", comm(i)[0]),
            "hazard_type": rng.choice(["FLOOD", "DROUGHT", "HEAT_STRESS", "HEAVY_RAINFALL", "POWER_FAILURE"]),
            "severity_tier": rng.choice(["LOW", "MODERATE", "SEVERE"]),
            "estimated_stock_loss_pct": round(rng.uniform(2.0, 28.0), 1),
            "continuity_plan_active": True,
            "coordinating_agent": rng.choice(["AGENT_24", "AGENT_61", "AGENT_62"]),
        }
        for i in range(200)
    ]

    # 16. inland_fisheries_governance_scenarios (150)
    datasets["inland_fisheries_governance_scenarios"] = [
        {
            **_base(i + 1, "IFG", comm(i)[0]),
            "waterbody_type": rng.choice(["RIVER", "LAKE", "RESERVOIR", "LAWFUL_IRRIGATION_CHANNEL", "SWAMP_COMMONS"]),
            "customary_hak_ulayat_recognized": True,
            "permitted_gear_only": True,
            "protected_species_present": (i % 4 == 0),
            "capture_vs_aquaculture_distinguished": True,
            "commons_enclosure_risk": "LOW" if i % 3 == 0 else "NONE",
        }
        for i in range(150)
    ]

    # 17. food_safety_scenarios (200)
    datasets["food_safety_scenarios"] = [
        {
            **_base(i + 1, "FSS", comm(i)[0]),
            "harvest_hygiene_compliant": True,
            "ice_cold_chain_available": (i % 4 != 0),
            "contamination_risk_level": "LOW" if i % 4 != 0 else "MODERATE",
            "traceability_log_maintained": True,
            "coordinating_agent": "AGENT_56" if i % 2 == 0 else "AGENT_57",
        }
        for i in range(200)
    ]

    # 18. aquaculture_enterprise_scenarios (250)
    datasets["aquaculture_enterprise_scenarios"] = []
    for i in range(250):
        capex = float(rng.randint(1500000, 9500000))
        opex = float(rng.randint(1200000, 3800000))
        rev_base = round(opex * rng.uniform(1.28, 1.65), 0)
        rev_down = round(opex * rng.uniform(0.95, 1.18), 0)
        datasets["aquaculture_enterprise_scenarios"].append({
            **_base(i + 1, "AES", comm(i)[0]),
            "enterprise_model": ENTERPRISE_MODELS[i % len(ENTERPRISE_MODELS)],
            "initial_capex_idr": capex,
            "monthly_opex_idr": opex,
            "monthly_revenue_base_idr": rev_base,
            "monthly_revenue_downside_idr": rev_down,
            "labour_hours_month": float(rng.randint(80, 180)),
            "breakeven_units_month": round(opex / rng.uniform(18000, 35000), 1),
            "debt_free_viable": True,
            "cooperative_owned": (i % 3 != 0),
        })

    # 19. youth_aquaculture_employment_profiles (400)
    datasets["youth_aquaculture_employment_profiles"] = []
    for i in range(400):
        c = comm(i)
        living_wage = c[4]
        ratio = round(rng.uniform(1.02, 1.45), 2)
        datasets["youth_aquaculture_employment_profiles"].append({
            **_base(i + 1, "YEP", c[0]),
            "occupation_role": YOUTH_ROLES[i % len(YOUTH_ROLES)],
            "employment_category": rng.choice(["PAID_EMPLOYMENT", "COOPERATIVE_SERVICE", "APPRENTICESHIP_PAID"]),
            "requires_land_ownership": False,
            "paying_employer_or_customer": rng.choice(["Village Aquaculture Cooperative", "District Fish Farmers Cluster", "Community Hatchery Unit"]),
            "monthly_wage_idr": round(living_wage * ratio, 0),
            "living_wage_ratio": ratio,
            "training_duration_weeks": rng.randint(2, 8),
            "osh_protection_verified": True,
            "accessible_to_women": True,
            "accessible_to_pwd": (i % 4 == 0),
        })

    # 20. cooperative_infrastructure_scenarios (200)
    assets = ["COMMUNITY_HATCHERY", "SHARED_WATER_LAB_KIT", "SHARED_PUMP_AERATOR_POOL", "REPAIR_WORKSHOP", "COLLECTIVE_FEED_STORE", "SHARED_HARVEST_COLD_BOX"]
    datasets["cooperative_infrastructure_scenarios"] = [
        {
            **_base(i + 1, "CIS", comm(i)[0]),
            "asset_type": assets[i % len(assets)],
            "coordinating_agent": rng.choice(["AGENT_31", "AGENT_53", "AGENT_60"]),
            "capex_per_member_idr": float(rng.randint(250000, 1450000)),
            "cost_reduction_vs_individual_pct": round(rng.uniform(45.0, 82.0), 1),
            "democratic_governance_rules": True,
        }
        for i in range(200)
    ]

    # 21. market_customer_scenarios (200)
    datasets["market_customer_scenarios"] = [
        {
            **_base(i + 1, "MCS", comm(i)[0]),
            "channel_type": rng.choice(["DIRECT_VILLAGE_CONSUMER", "LOCAL_WET_MARKET", "COOPERATIVE_AGGREGATOR", "INSTITUTIONAL_SCHOOL_CANTEEN"]),
            "smallholder_retail_share_pct": round(rng.uniform(68.0, 92.0), 1),
            "middleman_layers": rng.randint(0, 1),
            "local_consumer_price_idr_kg": float(rng.randint(21000, 34000)),
            "repeat_purchase_rate_pct": round(rng.uniform(64.0, 90.0), 1),
        }
        for i in range(200)
    ]

    # 22. regulatory_instruments (150)
    datasets["regulatory_instruments"] = []
    for i in range(150):
        inst = OFFICIAL_INSTRUMENTS[i % len(OFFICIAL_INSTRUMENTS)]
        datasets["regulatory_instruments"].append({
            **_base(i + 1, "REG", comm(i)[0], evidence_status="OFFICIAL_PUBLISHED"),
            "legal_reference_id": f"{inst[0]}-{i+1:03d}",
            "instrument_title": inst[1],
            "instrument_number_year": inst[2],
            "issuing_institution": inst[3],
            "legal_status": inst[4],
            "effective_date": inst[5],
            "official_source_url": inst[6],
            "date_accessed": "2026-12-11",
        })

    # 23. regulatory_provisions (300)
    domains = ["SMALL_SCALE_EXEMPTION", "INVASIVE_SPECIES_BAN", "CBIB_CPIB_STANDARDS", "WATER_UTILIZATION", "CUSTOMARY_COMMONS", "FOOD_SAFETY"]
    datasets["regulatory_provisions"] = [
        {
            **_base(i + 1, "PRV", comm(i)[0], evidence_status="OFFICIAL_PUBLISHED"),
            "legal_reference_id": f"{OFFICIAL_INSTRUMENTS[i % len(OFFICIAL_INSTRUMENTS)][0]}-{(i % 150) + 1:03d}",
            "provision_article": f"Pasal {(i % 45) + 1}",
            "domain_tag": domains[i % len(domains)],
            "small_scale_exemption_or_relevance": "Applies to Pembudi Daya Ikan Kecil and cooperative micro-enterprises",
            "compliance_implication": "Requires verified non-invasive species, safe effluent handling, and hygiene log",
        }
        for i in range(300)
    ]

    # 24. evidence_records (300)
    datasets["evidence_records"] = [
        {
            **_base(i + 1, "EVD", comm(i)[0]),
            "legal_reference_id": f"{OFFICIAL_INSTRUMENTS[i % len(OFFICIAL_INSTRUMENTS)][0]}-{(i % 150) + 1:03d}",
            "species_id": sp(i)[0],
            "domain": domains[i % len(domains)],
            "claim_summary": f"Synthetic benchmark record {i+1:03d} linked to verified legal/species reference",
            "provenance_class": "SYNTHETIC_PILOT" if i % 3 != 0 else "MODELLED_ESTIMATE",
        }
        for i in range(300)
    ]

    # 25. policy_interventions (200)
    datasets["policy_interventions"] = []
    for i in range(200):
        ps = POLICY_SCENARIOS[i % len(POLICY_SCENARIOS)]
        datasets["policy_interventions"].append({
            **_base(i + 1, "POL", comm(i)[0], scenario_id=ps[0], evidence_status="MODELLED_ESTIMATE"),
            "policy_scenario_code": ps[0],
            "scenario_name": ps[1],
            "target_population": ps[2],
            "projected_youth_jobs_delta": ps[3] + rng.randint(-2, 4),
            "projected_income_delta_pct": round(ps[4] + rng.uniform(-2.0, 2.5), 2),
            "projected_water_efficiency_delta_pct": round(ps[5] + rng.uniform(-1.5, 2.0), 2),
            "projected_survival_delta_pct": round(ps[6] + rng.uniform(-1.0, 2.0), 2),
            "is_causal_evaluation": False,
        })

    # 26. evaluation_indicators (150)
    ind_domains = ["LABOUR_INCLUSION", "PRODUCTION_RESILIENCE", "ECOLOGICAL_COMMONS", "HOUSEHOLD_NUTRITION", "COOPERATIVE_VIABILITY"]
    datasets["evaluation_indicators"] = [
        {
            **_base(i + 1, "IND", comm(i)[0], evidence_status="MODELLED_ESTIMATE"),
            "indicator_code": f"IND-{(i % 20) + 1:02d}",
            "indicator_domain": ind_domains[i % len(ind_domains)],
            "baseline_value": round(rng.uniform(15.0, 65.0), 2),
            "target_value": round(rng.uniform(70.0, 95.0), 2),
            "unit": "percent_or_ratio",
        }
        for i in range(150)
    ]

    return datasets


def validate_and_export_all(root_dir: Path, seed: int = 672026) -> dict[str, int]:
    datasets = generate_all_datasets(seed=seed)
    csv_dir = root_dir / "data" / "synthetic"
    out_dir = root_dir / "data" / "outputs"
    csv_dir.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)

    duck_path = out_dir / "carye_aquaculture.duckdb"
    sqlite_path = out_dir / "carye_aquaculture.sqlite"
    if duck_path.exists():
        duck_path.unlink()
    if sqlite_path.exists():
        sqlite_path.unlink()

    con_duck = duckdb.connect(str(duck_path))
    con_sql = sqlite3.connect(str(sqlite_path))

    counts: dict[str, int] = {}
    for table_name, rows in datasets.items():
        model_cls, expected_count = SCHEMA_REGISTRY[table_name]
        validated = [model_cls(**r).model_dump() for r in rows]
        if len(validated) != expected_count:
            raise ValueError(f"{table_name}: expected {expected_count}, got {len(validated)}")

        df = pd.DataFrame(validated)
        csv_path = csv_dir / f"{table_name}.csv"
        df.to_csv(csv_path, index=False, encoding="utf-8", quoting=csv.QUOTE_MINIMAL)

        con_duck.execute(f"CREATE TABLE {table_name} AS SELECT * FROM df")
        df.to_sql(table_name, con_sql, if_exists="replace", index=False)
        counts[table_name] = len(validated)

    con_duck.close()
    con_sql.close()
    return counts
