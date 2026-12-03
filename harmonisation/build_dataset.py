#!/usr/bin/env python3
"""Merge curator-reviewed proposals (reviewed/NOTE-xx.yaml) into one harmonised dataset.

Run:  uv run python harmonisation/build_dataset.py
Then: uv run linkml-validate -s src/albinism_schema/schema/albinism_schema.yaml harmonisation/Dataset-harmonised.yaml
      uv run python scripts/check_consistency.py harmonisation/Dataset-harmonised.yaml
"""

from pathlib import Path

import yaml

HERE = Path(__file__).parent
participants, variants, seen = [], [], set()
for path in sorted((HERE / "reviewed").glob("NOTE-*.yaml")):
    doc = yaml.safe_load(path.read_text())
    participants += doc.get("participants", [])
    for v in doc.get("variants", []):
        if v["id"] not in seen:
            seen.add(v["id"])
            variants.append(v)

dataset = {
    "id": "albinism_schema:DS002",
    "title": "Harmonised synthetic albinism notes (LLM-proposed, curator-reviewed)",
    "schema_version": "0.1.0",
    "participants": participants,
    "variants": variants,
}
out = HERE / "Dataset-harmonised.yaml"
out.write_text(yaml.safe_dump(dataset, sort_keys=False, width=100))
print(f"wrote {out} with {len(participants)} participants and {len(variants)} variants")
