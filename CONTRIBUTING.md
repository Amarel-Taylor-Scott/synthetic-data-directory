# Contributing

This is a curated directory of public **synthetic & mock data tools**. Listings
are pointers to upstream repos/homepages (name, org, category, license) — no
third-party code is vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Tool(...)` with the correct category, the
   `open_source` flag, the EXACT license (or `"Proprietary"` / a source-available
   license like `"Business Source License 1.1"`), a short note, and the canonical
   link. Omit anything you can't verify.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the project.

## Quality bar

- Record the EXACT license. Source-available licenses (BSL, etc.) are **not** OSI
  open source — set `open_source = False` and name the license.
- Categorize accurately (tabular vs LLM data-gen vs fake/mock vs managed).
- `python main.py generate` must leave `README.md` unchanged in CI.
