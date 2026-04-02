# TIC
Threat Intelligence Collector (modular rebuild).

This project collects, enriches, and reports intelligence for exactly these categories:
- `organizational_awareness`
- `articles`
- `geofeed`

`reporting` is generated output (category reports + executive summary).

## Requirements
- Python `>=3.11`
- Local Ollama runtime (LLM is required for enrichment workflows)

## Installation
From project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
```

## Ollama Setup
Default LLM settings are in `config/default.yaml`:
- provider: `ollama`
- host: `http://localhost:11434`
- model: `llama3.1`

Start Ollama and make sure a compatible model is available:

```bash
ollama serve
ollama pull llama3.1:latest
```

## Run TIC
Interactive CLI:

```bash
python3 app/main.py
```

After editable install, script entrypoint also works:

```bash
tic
```

## Main CLI Workflow
Main menu:
1. Run Collection
2. Reports
3. Configuration
4. Results
5. System
6. Quit

Collection flow:
- Choose pipeline (`organizational_awareness`, `articles`, `geofeed`, or run all)
- Enter lookback hours when prompted
- Press Enter to use default (`24`)

## Profiles
Source/collection behavior is profile-driven.

- Default profile is controlled by `config/default.yaml` -> `profiles.default`
- Runtime override: `TIC_PROFILE`
- Interactive switching is available via:
  - `Configuration -> Switch active profile`

Available profiles:
- `financial_institution` (current default)
- `healthcare`
- `standard`
- `full`

Examples:

```bash
TIC_PROFILE=healthcare python3 app/main.py
TIC_PROFILE=financial_institution python3 app/main.py
TIC_PROFILE=full python3 app/main.py
```

Profile definitions:
- `config/profiles/*.yaml`
- `config/feeds/source_registry.yaml`

## Outputs and Folder Layout
Per pipeline run:
- JSON payload: `results/<category>/<YYYYMMDD>/<HHMMSS>/<category>.json`
- Markdown report: `results/<category>/<YYYYMMDD>/<HHMMSS>/<category>.md`
- Pipeline log: `logs/<YYYYMMDD>/<category>_<HHMMSS>.log`

Incremental recovery artifacts:
- Articles:
  - `articles.partial.json`
  - `articles.entries.jsonl`
- GeoFeed:
  - `geofeed.partial.json`
  - `geofeed.entries.jsonl`
  - `llm_failures.jsonl`

Reporting outputs are written under:
- `results/reporting/<YYYYMMDD>/<HHMMSS>/`

## Configuration Files
Core:
- `config/default.yaml`

Category settings:
- `config/categories/organizational_awareness.yaml`
- `config/categories/articles.yaml`
- `config/categories/geofeed.yaml`

Feeds and sources:
- `config/feeds/organizational_awareness.yaml`
- `config/feeds/articles.yaml`
- `config/feeds/geofeed.yaml`
- `config/feeds/source_registry.yaml`

Threat actor and ATT&CK reference data:
- `config/actors/threat_actors.yaml`
- `config/mitre/enterprise_attack_techniques.json`

## Testing
Run all tests:

```bash
python3 -m pytest
```

Run a subset:

```bash
python3 -m pytest tests/unit
python3 -m pytest tests/integration
```

## Healthcare Relevance Scoring (Healthcare Profile Only)
Applied only when active profile is `healthcare`.
Added per entry in `articles` and `geofeed` as:
- `healthcare_relevance.score` (0-100)
- `healthcare_relevance.level` (`low`, `moderate`, `high`, `critical`)
- `healthcare_relevance.meter` (ASCII progress bar)
- `healthcare_relevance.confidence` (`low`, `medium`, `high`)
- `healthcare_relevance.factors` (0-4 factor values)

Formula:

```text
Healthcare Relevance Score (0-100) = max(0, ((L + PS + CC + AC + CR) - M) / 20 * 100)
```

Factors:
- `L`: Likelihood
- `PS`: Impact on patient safety
- `CC`: Impact on continuity of care
- `AC`: Asset criticality
- `CR`: Cascade risk
- `M`: Strength of existing mitigations (subtracted)

Notes:
- Unknowns are treated conservatively (not assumed safe).
- If `nl_healthcare_relevance` is `Not applicable`, patient-centric factors are capped to avoid false-high ratings.
- Scoring is deterministic and evidence-driven from extracted text/signals.

## Financial Relevance Scoring (Financial Institution Profile Only)
Applied only when active profile is `financial_institution`.
Added per entry in `articles` and `geofeed` as:
- `financial_relevance.score` (0-100)
- `financial_relevance.level` (`low`, `moderate`, `high`, `critical`)
- `financial_relevance.meter` (ASCII progress bar)
- `financial_relevance.confidence` (`low`, `medium`, `high`)
- `financial_relevance.factors` (0-4 factor values)

Formula:

```text
Financial Relevance Score (0-100) = max(0, ((L + FO + CA + AC + CR) - M) / 20 * 100)
```

Factors:
- `L`: Likelihood
- `FO`: Impact on financial operations
- `CA`: Impact on customer assets/data
- `AC`: Asset criticality
- `CR`: Cascade risk
- `M`: Strength of existing mitigations (subtracted)

Calculation details:
- Each factor is scored on a bounded scale `0..4`.
- Raw score:

```text
raw = (L + FO + CA + AC + CR) - M
```

- Raw is clamped to `0..20`.
- Normalized score:

```text
score = round((clamp(raw, 0, 20) / 20) * 100)
```

- If LLM `financial_relevance.score` is available, the final score is blended:

```text
final_score = round((heuristic_score * 0.7) + (llm_score * 0.3))
```

- If no LLM financial score is present, `final_score = heuristic_score`.
- If LLM financial label/reason says the item is not financially relevant (for example label `None`), financial-impact factors are capped low to reduce false-high ratings.

Level mapping:
- `0-24`: `low`
- `25-49`: `moderate`
- `50-74`: `high`
- `75-100`: `critical`

Confidence:
- Derived from financial-evidence term density in text.
- Reported as `low`, `medium`, or `high`.
