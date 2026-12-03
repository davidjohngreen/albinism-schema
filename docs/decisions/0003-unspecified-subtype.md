# 0003. Unknown subtype: broaden, never guess

**Status:** accepted, 2026-12-03

## Context

Clinic notes often say "OCA1" or "albinism, type unclear" before genetic testing.
Recording OCA1A in those cases would be over-specific and would wrongly trigger the
TYR consistency rule.

## Decision

- Use the most specific term the evidence supports. "OCA, subtype unknown" maps to
  `OCA_unspecified` (`MONDO:0018910`, *oculocutaneous albinism*).
- Diagnoses outside the schema's scope (for example suspected Hermansky-Pudlak
  syndrome) are **not** forced into the nearest code. They are left out and explained in
  `curation_notes`, and the gap is logged for a future schema version.

## Consequences

The consistency checker has no gene rule for `OCA_unspecified`, so these records pass
without a genotype, which matches the evidence.
