"""QA Tests: 26 Schemas, Record Counts, JSON Schemas, DuckDB/SQLite & Cross-Agent Integrity."""

import json
import sqlite3
from pathlib import Path

import duckdb
import pandas as pd
import pytest

from carye_aquaculture.jpais_integration import AGENT_CONTRACTS, validate_cross_agent_contract
from carye_aquaculture.regulatory import validate_regulatory_instrument
from carye_aquaculture.schemas import SCHEMA_REGISTRY

ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.parametrize("table_name,spec", list(SCHEMA_REGISTRY.items()))
def test_csv_exists_and_matches_target_count(table_name, spec):
    _, expected_count = spec
    csv_path = ROOT / "data" / "synthetic" / f"{table_name}.csv"
    assert csv_path.exists()
    df = pd.read_csv(csv_path)
    assert len(df) == expected_count


@pytest.mark.parametrize("table_name", list(SCHEMA_REGISTRY.keys()))
def test_json_schema_exists(table_name):
    schema_path = ROOT / "data" / "schemas" / f"{table_name}.schema.json"
    assert schema_path.exists()
    parsed = json.loads(schema_path.read_text(encoding="utf-8"))
    assert "properties" in parsed


@pytest.mark.parametrize("table_name", list(SCHEMA_REGISTRY.keys()))
def test_duckdb_and_sqlite_tables_populated(table_name):
    con_duck = duckdb.connect(str(ROOT / "data" / "outputs" / "carye_aquaculture.duckdb"), read_only=True)
    duck_count = con_duck.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
    con_duck.close()
    con_sql = sqlite3.connect(str(ROOT / "data" / "outputs" / "carye_aquaculture.sqlite"))
    sql_count = con_sql.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
    con_sql.close()
    assert duck_count == SCHEMA_REGISTRY[table_name][1]
    assert sql_count == SCHEMA_REGISTRY[table_name][1]


@pytest.mark.parametrize("agent_id", list(AGENT_CONTRACTS.keys()))
def test_cross_agent_contract_valid(agent_id):
    assert validate_cross_agent_contract(agent_id)


def test_regulatory_instruments_valid_official_urls():
    df = pd.read_csv(ROOT / "data" / "synthetic" / "regulatory_instruments.csv")
    for row in df.to_dict(orient="records"):
        ok, errs = validate_regulatory_instrument(row)
        assert ok, f"Invalid instrument {row['record_id']}: {errs}"


def test_regulatory_invalid_url_blocked():
    ok, errs = validate_regulatory_instrument({
        "legal_reference_id": "BAD-1",
        "instrument_title": "Unverified",
        "instrument_number_year": "0/2026",
        "issuing_institution": "Unknown",
        "legal_status": "BERLAKU",
        "effective_date": "2026-01-01",
        "official_source_url": "http://unofficial-blog.example.com",
        "date_accessed": "2026-12-11",
    })
    assert not ok
    assert errs
