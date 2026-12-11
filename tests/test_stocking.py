"""QA Tests: Stocking Density, Fingerling Quality & Production System Capex."""

from pathlib import Path
import pandas as pd
import pytest

from carye_aquaculture.hatchery import assess_fingerling_batch
from carye_aquaculture.production import evaluate_production_system, validate_stocking_density

ROOT = Path(__file__).resolve().parent.parent


def test_all_stocking_densities_within_safe_bounds():
    df = pd.read_csv(ROOT / "data" / "synthetic" / "stocking_scenarios.csv")
    for row in df.to_dict(orient="records"):
        ok, msg = validate_stocking_density(row["species_id"], float(row["stocking_density_per_m3"]))
        assert ok, msg


@pytest.mark.parametrize("species_id,excess_density", [
    ("SP-CLARIAS-GARIEPINUS", 250.0),
    ("SP-OREOCHROMIS-NILOTICUS", 90.0),
    ("SP-OSPHRONEMUS-GORAMY", 60.0),
])
def test_excessive_stocking_density_blocked(species_id, excess_density):
    ok, msg = validate_stocking_density(species_id, excess_density)
    assert not ok and "BLOCKED" in msg


def test_hatchery_fingerling_quality_check():
    df = pd.read_csv(ROOT / "data" / "synthetic" / "hatchery_fingerling_scenarios.csv")
    for row in df.to_dict(orient="records"):
        ok, issues = assess_fingerling_batch(row)
        assert ok, issues


def test_high_capex_system_flagged():
    ok, msg = evaluate_production_system({"initial_capex_idr": 15000000.0, "local_repairability_score": 55.0})
    assert not ok
    assert "HIGH_CAPEX_BARRIER" in msg
