"""Tests for the cross-record consistency rules in scripts/check_consistency.py."""

import importlib.util
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location("check_consistency", ROOT / "scripts" / "check_consistency.py")
check_consistency = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_consistency)

VALID = sorted((ROOT / "tests" / "data" / "valid").glob("*.yaml"))
BROKEN = sorted((ROOT / "tests" / "data" / "consistency").glob("*.yaml"))

# Each broken file must produce an error containing this text.
EXPECTED = {
    "age-inconsistent": "does not match visit date",
    "curated-before-visit": "before the visit",
    "dangling-variant": "unknown variant",
    "duplicate-participant-id": "duplicate identifier",
    "hemizygous-autosomal": "hemizygous call on OCA2",
    "oca1a-without-tyr": "no TYR genotype",
}


@pytest.mark.parametrize("path", VALID, ids=lambda p: p.name)
def test_valid_data_is_consistent(path):
    errors, _ = check_consistency.check(yaml.safe_load(path.read_text()))
    assert errors == []


@pytest.mark.parametrize("path", BROKEN, ids=lambda p: p.name)
def test_broken_data_is_caught(path):
    errors, _ = check_consistency.check(yaml.safe_load(path.read_text()))
    assert any(EXPECTED[path.stem] in e for e in errors), errors


def test_every_broken_file_has_an_expectation():
    assert {p.stem for p in BROKEN} == set(EXPECTED)
