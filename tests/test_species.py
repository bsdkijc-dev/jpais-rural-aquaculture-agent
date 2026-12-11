"""QA Tests: Species Identification, Native/Introduced Status & Permen KP 19/2020 Safeguards."""

from pathlib import Path
import pandas as pd
import pytest

from carye_aquaculture.species import PROHIBITED_SPECIES_PERMEN_KP_19_2020, check_species_safeguard

ROOT = Path(__file__).resolve().parent.parent


def test_all_synthetic_species_pass_safeguard():
    df = pd.read_csv(ROOT / "data" / "synthetic" / "fish_species_profiles.csv")
    for row in df.to_dict(orient="records"):
        ok, msg = check_species_safeguard(row)
        assert ok, msg


@pytest.mark.parametrize("sci_name", sorted(PROHIBITED_SPECIES_PERMEN_KP_19_2020))
def test_prohibited_invasive_species_blocked(sci_name):
    ok, msg = check_species_safeguard({
        "scientific_name": sci_name,
        "prohibited_permen_kp_19_2020": True,
        "native_status": "PROHIBITED_INVASIVE",
        "invasive_risk_level": "HIGH_BLOCKED",
    })
    assert not ok
    assert "BLOCKED" in msg
