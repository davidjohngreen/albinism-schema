# albinism-schema

A [LinkML](https://linkml.io) schema for harmonised **albinism phenotype, biomarker and
genotype data**, with ontology bindings, three layers of validation, provenance on every
record, and an AI-assisted curation workflow with human review.

> **All data in this repository are synthetic.** No real patient data are used. ACMG
> classifications in the examples are illustrative, not clinical assertions.

## What it models

```mermaid
erDiagram
    PARTICIPANT ||--o{ DIAGNOSIS : has
    PARTICIPANT ||--o{ PHENOTYPIC_FEATURE : has
    PARTICIPANT ||--o{ GENOTYPE : has
    PARTICIPANT ||--o{ VISIT : attends
    VISIT ||--|{ MEASUREMENT : has
    GENOTYPE }o--|| VARIANT : "is a call of"
```

| Class | Bound to | Example |
|---|---|---|
| Diagnosis | MONDO | OCA1A = `MONDO:0008745` |
| PhenotypicFeature | HPO, UBERON | Hypoplasia of the fovea = `HP:0007750`, at fovea centralis = `UBERON:0001786` |
| Measurement | UO (and local terms) | foveal pit depth in micrometres = `UO:0000017`; visual acuity in logMAR (local) |
| Genotype / Variant | GENO, HGNC, HGVS | heterozygous = `GENO:0000135`; TYR = `HGNC:12442`; `NM_000372.5` `c.1118C>A` |
| Provenance | ECO, PROV-O | physical examination evidence used in manual assertion = `ECO:0001246` |

The full conceptual model is in [`docs/conceptual-model.mmd`](docs/conceptual-model.mmd).
The ER diagram generated from the schema is in [`docs/er-diagram.md`](docs/er-diagram.md).

## Quick start

```bash
just setup                                   # first time: install and generate
just test                                    # schema, Python model, valid and invalid examples, consistency tests
just consistency                             # cross-record rules on the example data
just check-terms                             # check every ontology ID against the latest releases (downloads ~110 MB)
uv run linkml-validate -s src/albinism_schema/schema/albinism_schema.yaml tests/data/valid/Dataset-001.yaml
```

## Validation in three layers

1. **Schema validation** (`linkml-validate`): types, required fields, cardinality,
   patterns (IDs, RefSeq transcripts, HGVS), numeric ranges, enums, and per-record
   **rules**. For example, visual acuity must be in logMAR and between -0.3 and 3.0.
2. **Cross-record consistency** ([`scripts/check_consistency.py`](scripts/check_consistency.py)):
   rules that compare records with each other, which JSON-Schema-based validation cannot
   express. For example, an OCA1A diagnosis needs a disease-causing TYR variant, recessive
   subtypes need two alleles, identifiers are unique, genotypes point to real variants,
   age agrees with dates, and records are not curated before the event.
3. **Term validity** ([`scripts/check_terms.py`](scripts/check_terms.py)): every ontology
   ID in the schema exists in the latest release, is not obsolete, and has the label the
   schema claims. HPO terms must sit under *Phenotypic abnormality*.

Each layer has deliberately broken test files: `tests/data/invalid/` (9 files, layer 1)
and `tests/data/consistency/` (6 files, layer 2). CI checks that every one of them fails
for the right reason.

## Key design decisions

- **Variant is separate from Genotype.** A variant (HGVS, gene, ACMG class) is defined once.
  A genotype is one participant's call on it, with zygosity. Reclassifying a variant is
  then one edit, and compound heterozygotes are two genotype records.
- **Zygosity, not 0/1/2 dosage.** Dosage suits genome-wide arrays. Clinical curation
  records only carried variants, with GENO-coded zygosity that needs no codebook.
- **Measurements hang off Visits.** Results from the same appointment stay linked, and
  visit-level facts (date, age) are stored once.
- **One generic Measurement class** (assay, value, unit, laterality, method) instead of a
  column per test. New biomarkers need a new enum value, not a schema redesign. Rules
  tie each assay to its unit and plausible range.
- **Provenance via an abstract parent.** `CuratedRecord` carries a required provenance
  slot, and six classes inherit it.
- **Absent is not the same as unrecorded.** `PhenotypicFeature.excluded: true` records a
  feature that was looked for and not found.
- **Gaps are documented, not hidden.** logMAR has no UO term ([decision 0001](docs/decisions/0001-logmar-unit.md));
  assay names are local ([0002](docs/decisions/0002-assay-terms.md)); unknown subtypes are
  broadened rather than guessed ([0003](docs/decisions/0003-unspecified-subtype.md)).
- **Static enums, with a dynamic one defined.** `EyePhenotypeDynamicEnum` shows how a
  dynamic enum would draw terms from an HPO branch. Validation uses the curated static
  list, and the term checker enforces the same branch rule.

## FAIR

- **Findable/Accessible:** persistent schema URI (`https://w3id.org/davidjohngreen/albinism-schema`,
  not yet registered), public repository, and generated documentation published to GitHub Pages.
- **Interoperable:** CURIEs for every coded value, prefixes resolving to OBO PURLs, and
  generated JSON Schema, OWL, SHACL, SQL DDL and Python/Pydantic models.
- **Reusable:** Apache-2.0 licence, provenance on every record, a [curation guideline](docs/curation_guideline.md),
  a semantically versioned schema ([CHANGELOG](CHANGELOG.md)), and `schema_version` stamped on each dataset.

## AI-assisted harmonisation

[`harmonisation/`](harmonisation/) holds 18 messy synthetic clinic notes and a script that
asks Claude to propose schema-shaped records. Each proposal is validated straight away,
then reviewed by a curator, and every correction is logged with a reason in
`corrections_log.csv`. **Status: the scaffold is in place; the review is in progress.**

## Repository layout

```
src/albinism_schema/schema/albinism_schema.yaml   the schema (the only hand-edited model file)
src/albinism_schema/datamodel/                    generated Python dataclasses and Pydantic models
tests/data/valid|invalid|consistency/             example and counter-example data
scripts/                                          consistency and term checkers
harmonisation/                                    LLM-assisted curation workflow
docs/                                             curation guideline, decision records, diagrams
```

## How this was built

This is a learning project. It was developed with AI assistance (Claude), which drafted
code and documentation that I reviewed and adapted. The modelling decisions above, and
the review of AI-proposed curation in `harmonisation/`, are mine.

Built from the official [linkml-project-copier](https://github.com/linkml/linkml-project-copier) template.
