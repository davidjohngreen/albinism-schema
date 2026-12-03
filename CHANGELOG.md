# Changelog

The schema follows [semantic versioning](https://semver.org/): a major version for changes
that make existing data invalid, a minor version for new optional slots, classes or enum
values, and a patch version for documentation and description fixes. Datasets record
the version they were curated against in `schema_version`.

## 0.1.0 (2026-12-03)

- First release: Participant, Visit, Measurement, Diagnosis, PhenotypicFeature, Genotype,
  Variant and Provenance.
- Enums bound to MONDO, HPO, UBERON, UO, GENO, ECO, PATO and HGNC. All 42 term IDs
  checked against the latest ontology releases.
- Per-record rules (assay, unit and range) in the schema. Cross-record rules in
  `scripts/check_consistency.py`.
