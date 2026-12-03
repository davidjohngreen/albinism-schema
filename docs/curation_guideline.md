# Curation guideline: albinism phenotype and biomarker data

This guideline is for anyone turning clinic letters, genetic reports or imaging reports
into records that conform to `albinism_schema` (version 0.1.0). Follow it in order.

## 1. Before you start

- Work only on **synthetic or properly de-identified** data. Never record names, full
  dates of birth, NHS numbers or addresses. Record year of birth only.
- Have the source document's ID ready. Every record you create must point to it.

## 2. One participant at a time

1. Create the participant: `id` (`albinism_schema:P###`), `year_of_birth`, `sex`.
2. Add **diagnoses**, then **phenotypic features**, then **genotypes**, then **visits**.
3. Add provenance to every record (section 6).
4. Validate (section 7) before moving to the next participant.

## 3. Diagnoses (MONDO)

- Pick the most specific subtype the **evidence** supports, not the one the letter implies.
- Clinical suspicion only, or no subtype given: use `OCA_unspecified`.
- Never upgrade a diagnosis because of a single heterozygous variant.
- A diagnosis outside `AlbinismDiseaseEnum`: do not force a code. Leave it out, explain it
  in `curation_notes`, and flag it to the schema maintainer (see decision 0003).

## 4. Phenotypic features (HPO)

- Map to a value in `AlbinismPhenotypeEnum`. Common synonyms:

  | Note says | Record |
  |---|---|
  | wobbly eyes, pendular / jerk nystagmus | `nystagmus` |
  | TIDs, iris translucency, retroillumination defects | `iris_transillumination_defect` |
  | no foveal pit, flat fovea, FH | `foveal_hypoplasia` |
  | excess crossing / misrouting on VEP | `optic_nerve_misrouting` |
  | squint, esotropia, exotropia | `strabismus` |

- **Negation:** if the note says a feature was examined and is absent ("no squint",
  "nystagmus absent"), record it with `excluded: true`. If the note does not mention it,
  record nothing. Absent and not recorded are different facts.
- Add `anatomical_site` (UBERON) when the feature has an obvious location.

## 5. Genotypes and variants

- Define each variant **once** in the dataset's `variants` list, with `gene`, a versioned
  MANE Select `transcript` (e.g. `NM_000372.5` for TYR), `hgvs_c` and, if given, `hgvs_p`.
- Each participant's genotype points to the variant by ID and gives `zygosity`.
- Compound heterozygote: two genotype records, both `heterozygous`. Homozygote: one record.
- `hemizygous` is only for X-linked genes (GPR143) in males.
- Copy the ACMG classification from the report. Do not reclassify.

## 6. Visits, measurements and provenance

- One visit per clinic date. Record `age_at_visit` in years (one decimal place).
- Visual acuity in **logMAR**. Convert Snellen with logMAR = log10(denominator / numerator):
  6/36 is 0.78, and 20/100 is 0.70. Say you converted it in the visit's `curation_notes`.
- Foveal pit depth in micrometres. Foveal hypoplasia grade 0 to 4 as `grade`.
- Give `laterality` for every measurement (`left`, `right` or `both`).
- **Provenance** on every curated record: `source_type`, `source_id`, `curator` (your
  initials), `curation_date`, and `evidence` (ECO). Use `curation_notes` for any judgement call.
- If an LLM proposed the record, use `source_type: llm_proposal_reviewed` and log every
  change you made in `harmonisation/corrections_log.csv`.

## 7. Validate before you commit

```bash
uv run linkml-validate -s src/albinism_schema/schema/albinism_schema.yaml <your-file>.yaml
uv run python scripts/check_consistency.py <your-file>.yaml
```

Fix every `[ERROR]`. Read every `[WARNING]` and either fix it or explain it in
`curation_notes`. Then commit. CI runs the same checks on every push.

## 8. When the schema cannot say it

Do not bend the data to fit. Write it in `curation_notes`, and open an issue describing
the gap. Schema changes follow semantic versioning (see `CHANGELOG.md`).
