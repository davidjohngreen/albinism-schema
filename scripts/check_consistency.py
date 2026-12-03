#!/usr/bin/env python3
"""Cross-record consistency checks that LinkML schema validation cannot express.

linkml-validate checks each record against its class (types, required fields,
enums, patterns, ranges, and per-record rules). The rules below compare records
with each other, so they live here instead. Run:

    uv run python scripts/check_consistency.py tests/data/valid/Dataset-001.yaml

Exit code 0 = no errors (warnings are allowed), 1 = at least one error.
"""

from __future__ import annotations

import sys
from collections import Counter
from datetime import date
from pathlib import Path

import yaml

# Expected causal gene for each albinism subtype.
DISEASE_GENE = {
    "OCA1A": "TYR",
    "OCA1B": "TYR",
    "OCA2": "OCA2",
    "OCA3": "TYRP1",
    "OCA4": "SLC45A2",
    "OA1": "GPR143",
}
X_LINKED = {"OA1"}
DISEASE_CAUSING = {"pathogenic", "likely_pathogenic"}


def check(data: dict) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    # Rule 1: identifiers are unique across the whole dataset.
    ids = [p["id"] for p in data.get("participants", [])]
    ids += [v["id"] for p in data.get("participants", []) for v in p.get("visits", [])]
    ids += [v["id"] for v in data.get("variants", [])]
    for dup, n in Counter(ids).items():
        if n > 1:
            errors.append(f"duplicate identifier {dup} used {n} times")

    variants = {v["id"]: v for v in data.get("variants", [])}

    for p in data.get("participants", []):
        pid = p["id"]
        calls = []

        # Rule 2: every genotype points to a variant that exists.
        for g in p.get("genotypes", []):
            v = variants.get(g["variant"])
            if v is None:
                errors.append(f"{pid}: genotype refers to unknown variant {g['variant']}")
            else:
                calls.append((v, g["zygosity"]))

        # Rule 3: a molecular diagnosis needs a disease-causing variant in the right gene.
        for d in p.get("diagnoses", []):
            disease = d["disease"]
            gene = DISEASE_GENE.get(disease)
            if gene is None:
                continue
            gene_calls = [(v, z) for v, z in calls if v["gene"] == gene]
            causal = [(v, z) for v, z in gene_calls if v["acmg_classification"] in DISEASE_CAUSING]
            if not gene_calls:
                errors.append(f"{pid}: diagnosis {disease} but no {gene} genotype recorded")
                continue
            if not causal:
                warnings.append(
                    f"{pid}: diagnosis {disease} but no {gene} variant is pathogenic or likely pathogenic"
                )
                continue
            # Rule 4: recessive subtypes need two hits (homozygous, or two heterozygous calls).
            if disease in X_LINKED:
                if p.get("sex") == "male" and not any(z == "hemizygous" for _, z in causal):
                    warnings.append(f"{pid}: {disease} in a male usually shows a hemizygous {gene} call")
            else:
                hits = sum(2 if z == "homozygous" else 1 for _, z in causal)
                if hits < 2:
                    warnings.append(
                        f"{pid}: {disease} is recessive but only one disease-causing {gene} allele is recorded"
                    )

        # Rule 5: hemizygous calls only make sense for X-linked genes in males.
        for v, z in calls:
            if z == "hemizygous" and (v["gene"] != "GPR143" or p.get("sex") != "male"):
                errors.append(f"{pid}: hemizygous call on {v['gene']} for sex {p.get('sex')}")

        # Rule 6: age at visit agrees with visit date and year of birth (within 1 year).
        yob = p.get("year_of_birth")
        for vis in p.get("visits", []):
            vdate = date.fromisoformat(str(vis["visit_date"]))
            if yob is not None:
                implied = vdate.year - yob
                if abs(vis["age_at_visit"] - implied) > 1.0:
                    errors.append(
                        f"{pid} {vis['id']}: age_at_visit {vis['age_at_visit']} does not match "
                        f"visit date {vdate} and year of birth {yob} (about {implied})"
                    )
            # Rule 7: a record cannot be curated before the event it describes.
            cdate = date.fromisoformat(str(vis["provenance"]["curation_date"]))
            if cdate < vdate:
                errors.append(f"{pid} {vis['id']}: curated on {cdate}, before the visit on {vdate}")

    return errors, warnings


def main(paths: list[str]) -> int:
    failed = False
    for path in paths:
        data = yaml.safe_load(Path(path).read_text())
        errors, warnings = check(data)
        for w in warnings:
            print(f"[WARNING] {path}: {w}")
        for e in errors:
            print(f"[ERROR] {path}: {e}")
        if errors:
            failed = True
        elif not warnings:
            print(f"{path}: no consistency issues found")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
