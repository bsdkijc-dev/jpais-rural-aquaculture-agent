"""QA Tests: Privacy Protection, PII Absence, Synthetic Separation & Non-Causal Policy Flag."""

from pathlib import Path
import pandas as pd
import pytest

from carye_aquaculture.evaluation import check_privacy_and_synthetic_separation, summarize_policy_scenarios
from carye_aquaculture.schemas import SCHEMA_REGISTRY

ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.parametrize("table_name", list(SCHEMA_REGISTRY.keys()))
def test_all_tables_have_synthetic_flag_true_and_no_pii(table_name):
    df = pd.read_csv(ROOT / "data" / "synthetic" / f"{table_name}.csv")
    assert df["synthetic_flag"].all()
    for row in df.head(25).to_dict(orient="records"):
        ok, errs = check_privacy_and_synthetic_separation(row)
        assert ok, errs


@pytest.mark.parametrize("pii_value", ["3201011234560001", "081234567890", "farmer@example.com"])
def test_pii_detection_blocks_record(pii_value):
    ok, errs = check_privacy_and_synthetic_separation({
        "evidence_status": "SYNTHETIC_PILOT",
        "synthetic_flag": True,
        "notes": pii_value,
    })
    assert not ok and errs


def test_policy_interventions_non_causal_and_all_8_scenarios_present():
    df = pd.read_csv(ROOT / "data" / "synthetic" / "policy_interventions.csv")
    assert not df["is_causal_evaluation"].any()
    summary = summarize_policy_scenarios(df.to_dict(orient="records"))
    assert len(summary) == 8
