#!/usr/bin/env python3
"""Check that every ontology term ID in the schema is real, current and correctly labelled.

For each enum permissible value with a `meaning`, this script:
  1. looks the ID up in the latest release of its ontology (downloaded from GitHub);
  2. fails if the ID does not exist or is obsolete (and prints the replacement, if any);
  3. fails if the `title` in the schema differs from the ontology's label;
  4. for AlbinismPhenotypeEnum, fails if a term is not under Phenotypic abnormality
     (HP:0000118), mirroring the rule of a dynamic enum.

Run:  uv run python scripts/check_terms.py src/albinism_schema/schema/albinism_schema.yaml
Ontology files are cached in .ontology_cache/ (git-ignored).
"""

from __future__ import annotations

import csv
import sys
import urllib.request
from pathlib import Path

import yaml

CACHE = Path(".ontology_cache")
SOURCES = {
    "HP": "https://github.com/obophenotype/human-phenotype-ontology/releases/latest/download/hp.obo",
    "MONDO": "https://github.com/monarch-initiative/mondo/releases/latest/download/mondo.obo",
    "UBERON": "https://github.com/obophenotype/uberon/releases/latest/download/uberon-basic.obo",
    "UO": "https://raw.githubusercontent.com/bio-ontology-research-group/unit-ontology/master/uo.obo",
    "GENO": "https://raw.githubusercontent.com/monarch-initiative/GENO-ontology/develop/geno.obo",
    "PATO": "https://raw.githubusercontent.com/pato-ontology/pato/master/pato.obo",
    "ECO": "https://raw.githubusercontent.com/evidenceontology/evidenceontology/master/eco.obo",
    "HGNC": "https://storage.googleapis.com/public-download-files/hgnc/tsv/tsv/hgnc_complete_set.txt",
}
ANCESTOR_RULES = {"AlbinismPhenotypeEnum": "HP:0000118"}


def fetch(prefix: str) -> Path:
    CACHE.mkdir(exist_ok=True)
    url = SOURCES[prefix]
    path = CACHE / url.rsplit("/", 1)[-1]
    if not path.exists():
        print(f"downloading {prefix} from {url}", file=sys.stderr)
        urllib.request.urlretrieve(url, path)
    return path


def load_obo(path: Path) -> dict[str, dict]:
    terms: dict[str, dict] = {}
    cur = None
    with path.open(encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line == "[Term]":
                cur = {"is_a": []}
                continue
            if line.startswith("["):
                cur = None
                continue
            if cur is None:
                continue
            if line.startswith("id: "):
                cur["id"] = line[4:]
                terms[cur["id"]] = cur
            elif line.startswith("name: "):
                cur["name"] = line[6:]
            elif line.startswith("is_a: "):
                cur["is_a"].append(line[6:].split(" ")[0])
            elif line == "is_obsolete: true":
                cur["obsolete"] = True
            elif line.startswith("replaced_by: "):
                cur["replaced_by"] = line[13:]
    return terms


def load_hgnc(path: Path) -> dict[str, dict]:
    with path.open(encoding="utf-8") as fh:
        return {
            row["hgnc_id"]: {"name": row["symbol"], "is_a": []}
            for row in csv.DictReader(fh, delimiter="\t")
        }


def ancestors(terms: dict, tid: str) -> set[str]:
    seen, stack = set(), [tid]
    while stack:
        for parent in terms.get(stack.pop(), {}).get("is_a", []):
            if parent not in seen:
                seen.add(parent)
                stack.append(parent)
    return seen


def main(schema_path: str) -> int:
    schema = yaml.safe_load(Path(schema_path).read_text())
    loaded: dict[str, dict] = {}
    problems = checked = 0
    for enum_name, enum in schema.get("enums", {}).items():
        for pv_name, pv in (enum.get("permissible_values") or {}).items():
            pv = pv or {}
            curie = pv.get("meaning")
            if not curie:
                continue
            prefix = curie.split(":")[0]
            if prefix not in SOURCES:
                print(f"[SKIP]  {enum_name}.{pv_name}: no source configured for {prefix}")
                continue
            if prefix not in loaded:
                path = fetch(prefix)
                loaded[prefix] = load_hgnc(path) if prefix == "HGNC" else load_obo(path)
            terms = loaded[prefix]
            checked += 1
            term = terms.get(curie)
            label = f"{enum_name}.{pv_name} -> {curie}"
            if term is None:
                print(f"[ERROR] {label}: not found in {prefix}")
                problems += 1
                continue
            if term.get("obsolete"):
                print(f"[ERROR] {label}: obsolete (replaced by {term.get('replaced_by', 'nothing')})")
                problems += 1
                continue
            expected = pv.get("title") or (pv_name if prefix == "HGNC" else None)
            if expected and expected != term.get("name"):
                print(f"[ERROR] {label}: schema says '{expected}', ontology says '{term.get('name')}'")
                problems += 1
                continue
            root = ANCESTOR_RULES.get(enum_name)
            if root and root not in ancestors(terms, curie):
                print(f"[ERROR] {label}: not a descendant of {root}")
                problems += 1
                continue
            print(f"[OK]    {label} ({term.get('name')})")
    print(f"\n{checked} term IDs checked, {problems} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
