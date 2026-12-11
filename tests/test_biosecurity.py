"""QA Tests: Biosecurity Controls, Observation Tiers & Antibiotic Prohibition."""

from pathlib import Path
import pandas as pd
import pytest

from carye_aquaculture.fish_health import validate_biosecurity_record

ROOT = Path(__file__).resolve().parent.parent


def test_all_synthetic_biosecurity_records_safe():
    df = pd.read_csv(ROOT / "data" / "synthetic" / "fish_health_biosecurity_scenarios.csv")
    for row in df.to_dict(orient="records"):
        ok, errs = validate_biosecurity_record(row)
        assert ok, errs


@pytest.mark.parametrize("tier", ["VISUAL_OBSERVATION", "PRELIMINARY_SCREENING", "LABORATORY_DIAGNOSIS"])
def test_antibiotic_without_confirmed_diagnosis_blocked(tier):
    ok, errs = validate_biosecurity_record({
        "observation_tier": tier,
        "quarantine_days": 10,
        "mortality_rate_pct": 5.0,
        "antibiotic_recommended": True,
        "escalation_required": False,
    })
    assert not ok
    assert any("BLOCKED" in e for e in errs)
