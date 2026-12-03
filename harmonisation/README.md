# AI-assisted harmonisation (Stage 6)

**Status: scaffold ready, review not yet done.** The notes, script and log template
are in place. The proposals, the review and the corrections log are still to be done
by the curator.

All notes in `notes/` are **synthetic**. They were written to include the problems
real clinic letters have: Snellen instead of logMAR, unspecified subtypes ("OCA1"),
a single variant of uncertain significance, a syndrome outside the schema
(possible Hermansky-Pudlak), carrier females, and features recorded as absent.

## Workflow

1. **Propose.** `uv run python harmonisation/harmonise_with_llm.py` sends each note,
   with the schema, to Claude (`claude-opus-5-5`). Each proposal is saved in
   `proposals/` and validated straight away (`*.validation.txt`).
2. **Review.** Copy a proposal to `reviewed/`, check every field against the note,
   and fix it. Change the provenance `curator` to your initials and the `curation_date`
   to the review date.
3. **Log.** Add one row to `corrections_log.csv` for every change, with the reason.
   Use these error types: `wrong_term`, `missing_value`, `hallucinated_value`,
   `unit_conversion`, `negation`, `over_specific`, `schema_gap`, `format`.
4. **Build and validate.**
   ```bash
   uv run python harmonisation/build_dataset.py
   uv run linkml-validate -s src/albinism_schema/schema/albinism_schema.yaml harmonisation/Dataset-harmonised.yaml
   uv run python scripts/check_consistency.py harmonisation/Dataset-harmonised.yaml
   ```
5. **Summarise.** Count corrections by error type, and note what that says about where
   LLM-assisted curation needs a human check.

## What to watch for in review

- NOTE-03 and NOTE-16 give Snellen acuity: check the logMAR conversion.
- NOTE-07 says "OCA1" with no subtype: OCA1A would be over-specific.
- NOTE-08 has one VUS: no consistency rule should be "satisfied" by guessing a second allele.
- NOTE-10 suggests Hermansky-Pudlak syndrome, which is not in `AlbinismDiseaseEnum`.
- NOTE-05, NOTE-15 and others record absent features: check `excluded: true`.
