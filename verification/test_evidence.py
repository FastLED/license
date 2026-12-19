"""Audit stored observations without installing any of the ten provers."""

import hashlib
import json
from itertools import product

import pytest
from pilot import matrix
from replay import COMMANDS, ROOT, suite
from runner import validate_row


def test_frozen_inputs():
    for line in (ROOT / "freeze.sha256").read_text().splitlines():
        digest, name = line.split()
        assert hashlib.sha256((ROOT / "review" / name).read_bytes()).hexdigest() == digest


@pytest.fixture(scope="module")
def cases():
    values = suite()
    assert len(values) == 765
    assert len({tuple(c["row"]) for c in values}) == 508
    assert len({tuple(c["row"]) for c in values if c["blind"]}) == 329
    for case in values:
        row = case["row"]
        validate_row(row)
        assert len(row) == 8 and case["q"] == row[0]
        assert row[1:] == list(case["facts"].values()) + [0] * (7 - len(case["facts"]))
        assert case["events"] == sorted(case["events"], key=lambda e: e["t"])
    return values


@pytest.mark.parametrize("name", COMMANDS)
def test_cumulative_results(name, cases):
    results = ROOT / "results"
    final = json.loads((results / "final" / f"{name}.json").read_text())
    assert [r["level"] for r in final] == list(range(1, 10))
    for record in final:
        expected = [c["expected"] for c in cases if c["level"] <= record["level"]]
        assert record["count"] == len(expected)
        assert record["results"] == expected
    histories = matrix(final[1]["results"])
    assert len(histories) == 32
    assert {tuple(x.values())[:5] for x in histories} == set(product([0, 1], repeat=5))
    stage = "corrected" if name == "alloy" else "initial"
    previous = json.loads((results / stage / f"{name}.json").read_text())
    assert len(previous) == 8
    assert [r["results"] for r in previous] == [r["results"] for r in final[:8]]


def test_first_disagreement(cases):
    initial = json.loads((ROOT / "results/initial/alloy-raw.json").read_text())
    inputs = [c for c in cases if c["level"] <= 8]
    different = [
        (c["row"], v) for c, v in zip(inputs, initial["results"], strict=True) if c["expected"] != v
    ]
    assert len(different) == 16
    assert all(row[:3] == [8, 0, -1] and v == 2 for row, v in different)
