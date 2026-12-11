# CARYE-SAIFF-BFEA-EJ v1.0 (Micro-Agent 67)

Community Affordable Rural Youth Agricultural Sustainable Aquaculture, Inland Fisheries, Small-Scale Fish Farming & Blue Food Economic Justice Innovation Agent.

## Scope and Operating Model

- **System Designation:** JPAIS Rural Economic Justice, Poverty Reduction & Youth Employment Programme (Micro-Agent 67)
- **Operating Model:** Local-first, synthetic-first, zero-cost, evidence-based, commons-protecting, human-governed
- **Primary Geography:** Rural and peri-urban Indonesia (12 fictional communities in synthetic pilot)
- **Infrastructure:** Python 3.11+, Pydantic v2, DuckDB, SQLite, NetworkX, pytest

## Repository Contents

- `config/`: System settings, verified freshwater species reference (`Permen KP 19/2020` compliant), indicators, and hard-blocking validation rules
- `src/carye_aquaculture/`: 17 domain modules, Pydantic v2 schemas for 26 logical datasets, synthetic data generator, and JPAIS cross-agent contracts
- `data/synthetic/`: 26 UTF-8 CSV datasets (6,212 validated synthetic records, `synthetic_flag = True`)
- `data/schemas/`: 26 JSON Schema definitions
- `data/outputs/`: `carye_aquaculture.duckdb` and `carye_aquaculture.sqlite`
- `notebooks/`: 7 analytical Jupyter notebooks
- `tests/`: 253 automated QA and safeguard-blocking tests (`pytest`)
- `reports/`: 16 required deliverables plus Phase 1–4 governance and evaluation reports
- `docs/`: Technical documentation and GitHub Pages portal (`docs/index.html`)

## Quick Verification

```bash
PYTHONPATH=src pytest -q
```

## Provenance Notice

All community, farm, water-quality, employment, and enterprise records in `data/synthetic/` are synthetic (`synthetic_flag = True`, `evidence_status = SYNTHETIC_PILOT`). They are engineering and policy-simulation benchmarks and must not be represented as real-world Indonesian field measurements.
