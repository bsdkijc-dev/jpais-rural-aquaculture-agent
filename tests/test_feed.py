"""QA Tests: Feed Conversion Ratio (FCR), Feed Costs & Price Shock Simulation."""

from pathlib import Path
import pandas as pd
import pytest

from carye_aquaculture.feed import calculate_fcr, feed_cost_per_kg_fish, simulate_feed_price_shock

ROOT = Path(__file__).resolve().parent.parent


def test_fcr_consistency_in_dataset():
    df = pd.read_csv(ROOT / "data" / "synthetic" / "feed_feeding_scenarios.csv")
    for row in df.to_dict(orient="records"):
        calc = calculate_fcr(float(row["feed_supplied_kg"]), float(row["biomass_gained_kg"]))
        assert abs(calc - float(row["fcr"])) < 0.05


@pytest.mark.parametrize("feed_kg,biomass_kg,expected", [(120.0, 100.0, 1.2), (150.0, 100.0, 1.5), (180.0, 120.0, 1.5)])
def test_fcr_formula(feed_kg, biomass_kg, expected):
    assert calculate_fcr(feed_kg, biomass_kg) == expected


def test_circular_buffer_reduces_price_shock():
    unbuffered = simulate_feed_price_shock(12000.0, 30.0, circular_buffer_share=0.0)
    buffered = simulate_feed_price_shock(12000.0, 30.0, circular_buffer_share=0.5)
    assert buffered < unbuffered
    assert feed_cost_per_kg_fish(1.2, 10000.0) == 12000.0
