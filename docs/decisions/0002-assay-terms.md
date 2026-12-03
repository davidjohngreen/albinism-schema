# 0002. Assay names are local terms

**Status:** accepted, 2026-12-03

## Context

`Measurement.assay` says what was measured: visual acuity, foveal pit depth, or foveal
hypoplasia grade. We looked for assay or measurement terms in the ontologies already
used by the schema (HPO, UBERON, UO, MONDO, ECO). HPO has phenotype terms such as
*Abnormal best corrected visual acuity test* (`HP:0030534`), but these describe an
abnormal result, not the measurement itself. No term was found for foveal hypoplasia
grading. Assay ontologies such as OBI, NCIT, CMO and LOINC were **not** checked in this
version.

## Decision

Keep `AssayEnum` as three local values, each with a definition. Do not reuse phenotype
terms as assay terms, because "has reduced visual acuity" (a phenotype) and "visual
acuity was measured" (an assay) are different statements.

## Consequences

- Each assay is tied to exactly one unit and a plausible range by rules in the
  `Measurement` class, so the local terms are still tightly constrained.
- Follow-up: check LOINC, NCIT and CMO, and add `exact_mappings` where a match exists.
