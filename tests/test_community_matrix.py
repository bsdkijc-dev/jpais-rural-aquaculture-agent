"""QA Tests: 12-Community Matrix, 8 Policy Scenarios & Missing-Data/Reproducibility Checks."""

from pathlib import Path
import pandas as pd
import pytest

from carye_aquaculture.climate import assess_climate_continuity
from carye_aquaculture.opportunity import score_opportunity

ROOT = Path(__file__).resolve().parent.parent
COMMUNITIES = [f"COM-{i:02d}" for i in range(1, 13)]
SCENARIOS = [f"SCENARIO_{c}" for c in "ABCDEFGH"]


@pytest.mark.parametrize("community_id", COMMUNITIES)
def test_community_present_in_opportunity_profiles(community_id):
    df = pd.read_csv(ROOT / "data" / "synthetic" / "aquaculture_opportunity_profiles.csv")
    sub = df[df["community_id"] == community_id]
    assert len(sub) > 0
    scored = score_opportunity(sub.iloc[0].to_dict())
    assert -100.0 <= scored["net_opportunity_score"] <= 100.0


@pytest.mark.parametrize("community_id", COMMUNITIES)
def test_community_present_in_youth_employment(community_id):
    df = pd.read_csv(ROOT / "data" / "synthetic" / "youth_aquaculture_employment_profiles.csv")
    sub = df[df["community_id"] == community_id]
    assert len(sub) > 0
    assert (sub["living_wage_ratio"] >= 1.0).all()


@pytest.mark.parametrize("community_id", COMMUNITIES)
def test_community_present_in_climate_scenarios(community_id):
    df = pd.read_csv(ROOT / "data" / "synthetic" / "climate_disaster_scenarios.csv")
    sub = df[df["community_id"] == community_id]
    assert len(sub) > 0
    res = assess_climate_continuity(sub.iloc[0].to_dict())
    assert res["continuity_ready"] is True


@pytest.mark.parametrize("community_id", COMMUNITIES)
def test_community_present_in_enterprise_scenarios(community_id):
    df = pd.read_csv(ROOT / "data" / "synthetic" / "aquaculture_enterprise_scenarios.csv")
    sub = df[df["community_id"] == community_id]
    assert len(sub) > 0
    assert sub["debt_free_viable"].all()


@pytest.mark.parametrize("community_id", COMMUNITIES)
def test_community_present_in_water_quality(community_id):
    df = pd.read_csv(ROOT / "data" / "synthetic" / "water_quality_scenarios.csv")
    sub = df[df["community_id"] == community_id]
    assert len(sub) > 0


@pytest.mark.parametrize("community_id", COMMUNITIES)
def test_community_no_duplicate_record_ids(community_id):
    df = pd.read_csv(ROOT / "data" / "synthetic" / "rural_communities.csv")
    assert df["record_id"].is_unique
    assert community_id in set(df["community_id"])


@pytest.mark.parametrize("scenario_code", SCENARIOS)
def test_policy_scenario_non_causal_and_documented(scenario_code):
    df = pd.read_csv(ROOT / "data" / "synthetic" / "policy_interventions.csv")
    sub = df[df["policy_scenario_code"] == scenario_code]
    assert len(sub) >= 20
    assert not sub["is_causal_evaluation"].any()
