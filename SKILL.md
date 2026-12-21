---
name: synthetic-data-directory
description: Pure-stdlib curated directory and CLI for synthetic data, combinatorial evaluation dataset, and mock data generators across tabular/relational engines, LLM dataset generators, faker libraries, and managed platforms.
---

# synthetic-data-directory

Use this skill to list, filter (by category or OSI open-source license), search, export, and regenerate the curated directory of synthetic tabular, evaluation-dataset, and mock-data generators (`syndata-dir` / `python3 main.py`).

## Guarantees and Scope

- Pure Python 3.10+ standard library runtime (`argparse`, `csv`, `dataclasses`, `enum`, `json`, `pathlib`): zero third-party runtime dependencies and zero network calls.
- Schema-validated catalog (`data.py`): every `Tool` record captures `name`, `org`, `category` (`synthetic_tabular`, `llm_data_gen`, `faker_mock`, `managed`), `url`, OSI `open_source` status (distinguishing OSI licenses from BSL 1.1 source-available and proprietary tools), `license`, `note`, and `tags`.
- Deterministic `README.md` generation (`report.py` via `python3 main.py generate`) verified in CI via `git diff --exit-code README.md`.

## Deterministic CLI Workflow

```bash
# 1. List all synthetic data tools or filter OSI open-source / category subsets
python3 main.py list
python3 main.py list --open-source
python3 main.py list --category synthetic_tabular
python3 main.py list --category llm_data_gen

# 2. Search across names, organizations, capabilities, and tags
python3 main.py search question
python3 main.py search privacy
python3 main.py stats

# 3. Export machine-readable JSON or CSV
python3 main.py export --format json
python3 main.py export --format csv > /tmp/synthetic_data.csv

# 4. Regenerate README.md after updating data.py or report.py and run tests
python3 main.py generate
PYTHONPATH=. python3 -m pytest -q
```

## Continuous `0-100` Analog Confidence Integration

Synthetic multi-department enterprise fleets (`org-brain-generator`) and combinatorial interrogation sets (`interrogation-compiler`) seed realistic cross-role discrepancies and evaluation probes scored across continuous `0-100%` (`0-100`) Analog Confidence, Signal Strength, and Contention levels calibrated around **`70%` (`70/100`) Default Usable Confidence** (`default_usable_confidence_0_100 = 70`), verifying that sub-`70%` or contested records remain retained in the analog manifold with their exact `0-100` score.

## Reference Files

- Generated catalog overview: [README.md](README.md)
- LLM discovery index: [llms.txt](llms.txt)
- Curated tool registry: [data.py](data.py)
- License terms: [LICENSE](LICENSE)
