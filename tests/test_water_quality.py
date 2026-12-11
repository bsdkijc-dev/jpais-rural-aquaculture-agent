"""QA Tests: Water-Quality Units, Thresholds & Provenance."""

from pathlib import Path
import pandas as pd
import pytest

from carye_aquaculture.water_quality import UNITS, evaluate_water_quality

ROOT = Path(__file__).resolve().parent.parent


def test_water_quality_units_defined():
    assert UNITS["dissolved_oxygen_mg_l"] == "mg/L"
    assert UNITS["temperature_c"] == "C"
    assert UNITS["ammonia_nh3_mg_l"] == "mg/L"


def test_synthetic_water_quality_provenance_valid():
    df = pd.read_csv(ROOT / "data" / "synthetic" / "water_quality_scenarios.csv")
    assert set(df["sampling_method"].unique()).issubset({"LOW_COST_FIELD_KIT", "ACCREDITED_LAB_REFERENCE"})


@pytest.mark.parametrize("do_val,ph_val,nh3_val,expected_ok", [
    (4.5, 7.2, 0.02, True),
    (1.2, 7.2, 0.02, False),
    (4.5, 4.5, 0.02, False),
    (4.5, 9.5, 0.02, False),
    (4.5, 7.2, 0.15, False),
])
def test_water_quality_thresholds(do_val, ph_val, nh3_val, expected_ok):
    ok, _ = evaluate_water_quality({
        "dissolved_oxygen_mg_l": do_val,
        "ph": ph_val,
        "ammonia_nh3_mg_l": nh3_val,
        "sampling_method": "LOW_COST_FIELD_KIT",
    })
    assert ok is expected_ok
