#!/usr/bin/env python3
"""Ask Claude to turn messy synthetic clinic notes into schema-shaped YAML proposals.

The model only PROPOSES. A curator then reviews every proposal, corrects it,
logs each correction in corrections_log.csv, and saves the corrected file in
reviewed/. Only reviewed files go into the harmonised dataset.

Setup (once):   uv add --group dev anthropic
                export ANTHROPIC_API_KEY=...   (or: ant auth login)
Run:            uv run python harmonisation/harmonise_with_llm.py
                uv run python harmonisation/harmonise_with_llm.py NOTE-03   # one note

Each proposal is validated against the schema straight away, and the result is
written next to it (proposals/NOTE-xx.validation.txt), so you can see where the
model went wrong before you start reviewing.
"""

from __future__ import annotations

import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import anthropic

HERE = Path(__file__).parent
ROOT = HERE.parent
SCHEMA = ROOT / "src" / "albinism_schema" / "schema" / "albinism_schema.yaml"
NOTES = HERE / "notes"
PROPOSALS = HERE / "proposals"
MODEL = "claude-opus-5-5"

SYSTEM = """You are a biomedical data curator. You convert free-text clinic notes about
albinism into YAML that conforms to the LinkML schema given below.

Rules:
- Output ONE YAML document for a Dataset containing exactly one participant, plus any
  variants it needs in the dataset's `variants` list. Set schema_version to the schema's version.
- Use only permissible values that exist in the schema's enums. Never invent a code.
- Use the participant ID given in the note, written as albinism_schema:P### .
  Number visits albinism_schema:V### and variants albinism_schema:VAR### using the
  participant number (e.g. P103 -> V103, VAR1031, VAR1032).
- Every curated record needs provenance. Use source_type: llm_proposal_reviewed,
  source_id: the note ID, curator: "LLM-PROPOSAL", curation_date: today's date,
  and the most appropriate evidence value.
- Convert Snellen acuity to logMAR (logMAR = log10(denominator / numerator)) and say
  so in curation_notes.
- Record a feature as excluded: true only if the note says it was looked for and is absent.
- If the note does not support a value, leave it out. Do not guess a diagnosis or variant.
- If something cannot be expressed with the schema, explain it in curation_notes.
- Quote all dates. Reply with the YAML only, inside a ```yaml fenced block."""


def propose(client: anthropic.Anthropic, schema_text: str, note_id: str, note: str) -> str:
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        output_config={"effort": "high"},
        system=SYSTEM,
        messages=[{
            "role": "user",
            "content": (
                f"<schema>\n{schema_text}\n</schema>\n\n"
                f"Today's date: {date.today().isoformat()}\n"
                f"Note ID: {note_id}\n<note>\n{note}\n</note>"
            ),
        }],
    )
    if response.stop_reason == "refusal":
        raise RuntimeError(f"{note_id}: the model declined this request")
    text = "".join(block.text for block in response.content if block.type == "text")
    match = re.search(r"```yaml\n(.*?)```", text, re.DOTALL)
    return match.group(1) if match else text


def validate(path: Path) -> str:
    result = subprocess.run(
        ["linkml-validate", "-s", str(SCHEMA), str(path)],
        capture_output=True, text=True,
    )
    return (result.stdout + result.stderr).strip() or "No output"


def main(only: list[str]) -> None:
    client = anthropic.Anthropic()
    schema_text = SCHEMA.read_text()
    PROPOSALS.mkdir(exist_ok=True)
    for note_path in sorted(NOTES.glob("NOTE-*.txt")):
        note_id = note_path.stem
        if only and note_id not in only:
            continue
        out = PROPOSALS / f"{note_id}.yaml"
        print(f"{note_id}: asking {MODEL} ...")
        out.write_text(
            f"# Proposed by {MODEL} on {date.today().isoformat()}. NOT REVIEWED.\n"
            + propose(client, schema_text, note_id, note_path.read_text())
        )
        report = validate(out)
        (PROPOSALS / f"{note_id}.validation.txt").write_text(report + "\n")
        print(f"  {report.splitlines()[0]}")


if __name__ == "__main__":
    main(sys.argv[1:])
