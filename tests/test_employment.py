"""QA Tests: Youth Paid Employment, Living-Wage Benchmark, Inclusion & Enterprise Break-Even."""

from pathlib import Path
import pandas as pd
import pytest

from carye_aquaculture.employment import validate_youth_employment
from carye_aquaculture.enterprise import enterprise_sensitivity

ROOT = Path(__file__).resolve().parent.parent


def test_all_youth_employment_profiles_paid_and_landless():
    df = pd.read_csv(ROOT / "data" / "synthetic" / "youth_aquaculture_employment_profiles.csv")
    assert len(df["occupation_role"].unique()) >= 15
    for row in df.to_dict(orient="records"):
        ok, blocks = validate_youth_employment(row)
        assert ok, blocks


@pytest.mark.parametrize("bad_case", [
    {"requires_land_ownership": False, "paying_employer_or_customer": "", "living_wage_ratio": 1.1, "osh_protection_verified": True},
    {"requires_land_ownership": False, "paying_employer_or_customer": "Coop", "living_wage_ratio": 0.75, "osh_protection_verified": True},
    {"requires_land_ownership": False, "paying_employer_or_customer": "Coop", "living_wage_ratio": 1.1, "osh_protection_verified": False},
])
def test_unpaid_or_unsafe_youth_role_blocked(bad_case):
    ok, blocks = validate_youth_employment(bad_case)
    assert not ok and blocks


def test_enterprise_models_cover_15_models_and_sensitivity():
    df = pd.read_csv(ROOT / "data" / "synthetic" / "aquaculture_enterprise_scenarios.csv")
    assert len(df["enterprise_model"].unique()) >= 15
    for row in df.to_dict(orient="records"):
        res = enterprise_sensitivity(row)
        assert res["cost_coverage_base"] > 1.0
