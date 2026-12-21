"""Synthetic Data Directory: curated registry.

A catalog of tools to **generate synthetic & mock data**: synthetic tabular /
relational data, LLM-driven dataset generation, fake/mock data libraries, and
managed synthetic-data platforms.

Each entry records: name, org, category, whether it is open source, its license
(or "Proprietary"), a short note, and a canonical link (GitHub repo for OSS,
homepage for hosted services). Some tools are source-available under non-OSI
licenses (e.g. SDV's Business Source License): those are flagged accordingly.
Uncertain licenses/URLs are omitted rather than guessed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    synthetic_tabular = "synthetic_tabular"
    llm_data_gen = "llm_data_gen"
    faker_mock = "faker_mock"
    managed = "managed"

    @property
    def label(self) -> str:
        return {
            "synthetic_tabular": "Synthetic Tabular Data",
            "llm_data_gen": "LLM Dataset Generation",
            "faker_mock": "Fake / Mock Data",
            "managed": "Managed Platforms",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    org: str
    category: Category
    url: str               # GitHub repo for OSS, homepage for hosted services
    open_source: bool      # OSI open source (BSL/source-available => False)
    license: str           # SPDX-ish id, "Business Source License 1.1", or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry: curated, public synthetic-data tools (links only).
# Licenses verified to best effort; uncertain ones omitted.
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Synthetic tabular data ---
    Tool("SDV (Synthetic Data Vault)", "DataCebo", Category.synthetic_tabular,
         "https://github.com/sdv-dev/SDV", False, "Business Source License 1.1",
         note="Synthesize relational/tabular/time-series data (copulas, GANs).",
         tags=("tabular", "relational", "popular")),
    Tool("SmartNoise", "OpenDP", Category.synthetic_tabular,
         "https://github.com/opendp/smartnoise-sdk", True, "MIT",
         note="Differentially-private synthetic data and queries.",
         tags=("privacy", "dp")),
    Tool("org-brain-generator", "Teleion Labs", Category.synthetic_tabular,
         "https://github.com/Amarel-Taylor-Scott/org-brain-generator", True, "MIT",
         note="Pure-stdlib synthetic multi-department enterprise Org Brain fleet & 200K 0-100 analog question-set generator (70% default usable confidence).",
         tags=("enterprise", "sqlite", "question-sets", "analog", "stdlib")),

    # --- LLM dataset generation ---
    Tool("Distilabel", "Argilla", Category.llm_data_gen,
         "https://github.com/argilla-io/distilabel", True, "Apache-2.0",
         note="Generate & judge synthetic datasets for LLMs with AI feedback.",
         tags=("llm", "ai-feedback")),
    Tool("DataDreamer", "DataDreamer", Category.llm_data_gen,
         "https://github.com/datadreamer-dev/DataDreamer", True, "MIT",
         note="Prompting, synthetic data, and training workflows for LLMs.",
         tags=("llm", "workflows")),
    Tool("interrogation-compiler", "Amarel-Taylor-Scott", Category.llm_data_gen,
         "https://github.com/Amarel-Taylor-Scott/interrogation-compiler", True, "MIT",
         note="Deterministic combinatorial generator compiling code and document artifacts across a 46-dimension question taxonomy into structured evaluation interrogations.",
         tags=("evaluation", "questions", "combinatorial", "code")),

    # --- Fake / mock data ---
    Tool("Faker", "joke2k", Category.faker_mock,
         "https://github.com/joke2k/faker", True, "MIT",
         note="Generate fake names, addresses, and structured mock data.",
         tags=("mock", "python", "classic")),
    Tool("Mimesis", "lk-geimfari", Category.faker_mock,
         "https://github.com/lk-geimfari/mimesis", True, "MIT",
         note="Fast fake-data generator with many locales and providers.",
         tags=("mock", "locales")),

    # --- Managed platforms ---
    Tool("Gretel", "Gretel", Category.managed,
         "https://gretel.ai", False, "Proprietary",
         note="Managed platform for synthetic and privacy-safe data.",
         tags=("platform", "privacy")),
    Tool("Tonic.ai", "Tonic.ai", Category.managed,
         "https://www.tonic.ai", False, "Proprietary",
         note="De-identify and synthesize realistic test data.",
         tags=("test-data", "de-identify")),
    Tool("MOSTLY AI", "MOSTLY AI", Category.managed,
         "https://www.mostly.ai", False, "Proprietary",
         note="Generate privacy-safe synthetic structured data.",
         tags=("platform", "privacy")),
    Tool("YData", "YData", Category.managed,
         "https://ydata.ai", False, "Proprietary",
         note="Data-centric platform with synthetic data generation.",
         tags=("platform", "data-centric")),
]
