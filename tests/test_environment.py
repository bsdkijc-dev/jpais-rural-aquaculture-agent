"""QA Tests: Carrying Capacity, Effluent Safeguards, Commons & Food Safety."""

from pathlib import Path
import pandas as pd
import pytest

from carye_aquaculture.environmental import check_environmental_red_lines
from carye_aquaculture.fisheries import check_inland_commons_safeguard
from carye_aquaculture.waste import validate_circular_reuse

ROOT = Path(__file__).resolve().parent.parent


def test_effluent_untreated_discharge_blocked():
    ok, blocks = check_environmental_red_lines(
        {"rtrw_zoning_compliant": True, "watershed_carrying_capacity_ok": True, "effluent_sink_safe": True},
        {"untreated_discharge_to_public_water": True, "treatment_method": "UNTREATED_BLOCKED"},
    )
    assert not ok
    assert len(blocks) == 2


@pytest.mark.parametrize("field", ["rtrw_zoning_compliant", "watershed_carrying_capacity_ok", "effluent_sink_safe"])
def test_site_red_line_blocks(field):
    site = {"rtrw_zoning_compliant": True, "watershed_carrying_capacity_ok": True, "effluent_sink_safe": True}
    site[field] = False
    ok, blocks = check_environmental_red_lines(site)
    assert not ok and blocks


def test_synthetic_effluent_no_untreated_discharge():
    df = pd.read_csv(ROOT / "data" / "synthetic" / "effluent_waste_scenarios.csv")
    assert not df["untreated_discharge_to_public_water"].any()


def test_inland_commons_dataset_compliant():
    df = pd.read_csv(ROOT / "data" / "synthetic" / "inland_fisheries_governance_scenarios.csv")
    for row in df.to_dict(orient="records"):
        ok, blocks = check_inland_commons_safeguard(row)
        assert ok, blocks


def test_unverified_crop_reuse_blocked():
    ok, msg = validate_circular_reuse({"untreated_discharge_to_public_water": False, "crop_reuse_safety_verified": False})
    assert not ok and "BLOCKED" in msg
