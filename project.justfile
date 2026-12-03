## Add your own just recipes here. This is imported by the main justfile.

# Overriding recipes from the root justfile by adding a recipe with the same
# name in this file is not possible until a known issue in just is fixed,
# https://github.com/casey/just/issues/2540

# Cross-record consistency rules (e.g. OCA1A needs a TYR genotype)
[group('model development')]
consistency:
  uv run python scripts/check_consistency.py tests/data/valid/*.yaml

# Check every ontology term ID in the schema against the latest ontology releases
[group('model development')]
check-terms:
  uv run python scripts/check_terms.py {{source_schema_path}}

# Generate the ER diagram (Mermaid) into docs/
[group('model development')]
gen-erdiagram:
  uv run gen-erdiagram {{source_schema_path}} > docs/er-diagram.md
