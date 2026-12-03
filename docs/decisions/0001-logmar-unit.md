# 0001. logMAR has no ontology term: extend locally

**Status:** accepted, 2026-12-03

## Context

Visual acuity is the main functional outcome in albinism, and logMAR is the standard
research scale. Units in this schema are bound to the Units of Measurement Ontology (UO)
where possible (micrometre is `UO:0000017`).

We searched the latest UO release for "logMAR" and "visual acuity" and found nothing.
HPO does contain logMAR, but only inside pre-coordinated phenotype terms such as
`HP:0030541` *Unaided visual acuity 0.6 LogMAR*. Those terms mix a measurement, a value
and a unit into one phenotype, which is not what a unit field needs.

## Options considered

| Option | For | Against |
|---|---|---|
| Reuse an HPO "visual acuity X LogMAR" term | Already in an ontology | Mixes value and unit; only 0.1-step bins; unaided acuity only |
| Broaden to `UO:0000186` *dimensionless unit* | Valid UO ID | Loses the meaning; logMAR and Snellen decimal would look the same |
| Request a new UO term | Correct long-term fix | Not available now |
| **Local term `logMAR` in `UnitEnum`, with a definition** | Precise, honest, easy to map later | Not resolvable outside this project |

## Decision

Use a local permissible value `logMAR` with a written definition and no `meaning`.
Record values as numbers, and convert Snellen to logMAR at curation time
(logMAR = log10(denominator / numerator)), noting the conversion in `curation_notes`.

## Consequences

- `scripts/check_terms.py` skips this value, since it has no external ID.
- If a UO (or other) term is published, add it as `meaning` and bump the schema's minor version.
- A UO term request is a follow-up action.
