from pathlib import Path

import pytest

from formal.book.grammar import WORDS
from formal.book.guide import guide, interactive, markdown

RC3 = {name: next(iter(values)) for name, values in WORDS.items()}


def test_paths() -> None:
    tree = guide(RC3)
    seen: set[int] = set()

    def visit(i: int) -> None:
        if i in seen:
            return
        seen.add(i)
        step = tree[i]
        assert len(step.choices) >= 2
        for choice in step.choices:
            if choice.next is not None:
                assert choice.next > i
                visit(choice.next)

    visit(0)
    assert seen == set(range(len(tree)))
    for step in tree:
        assert 1 <= step.start <= step.end <= len(Path("LICENSE").read_bytes().splitlines())


def test_unchanged_still_checks_delivery() -> None:
    tree = guide(RC3)
    first = tree[0].choices[0]
    assert "unchanged" in first.condition
    assert first.next is not None
    assert "copies" in tree[first.next].question
    assert "source" in tree[first.next].choices[2].action


def test_guide() -> None:
    tree = guide(RC3)
    text = markdown(tree)
    page = interactive(tree)
    for step in tree:
        assert step.question in text and step.question in page
    for phrase in ["30 days", "first", "Exhibit C", "public fork", "private", "secret"]:
        assert phrase in text and phrase in page
    assert "ELSE IF" in text and "ELSE" in text
    assert "fetch(" not in page
    # Invalid / unknown rule values must still be rejected fail-closed.
    with pytest.raises(ValueError):
        guide(RC3 | {"interference": "999"})
    with pytest.raises(ValueError):
        guide(RC3 | {"unknown_slot": "x"})


@pytest.mark.parametrize(
    "path,expected",
    [
        ([0, 2, 1, 1, 1, 2], "source and instructions"),
        ([1, 0, 0, 1, 0, 0, 2, 2, 1, 1, 0, 0], "no outage grace"),
        ([1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 2], "within 30 days"),
        ([1, 0, 0, 0, 2, 1, 1, 1, 2], "for that act only"),
        ([1, 0, 2, 0, 1, 1, 2], "No public post yet"),
    ],
)
def test_checklist(path: list[int], expected: str) -> None:
    tree = guide(RC3)
    index: int | None = 0
    actions: list[str] = []
    for option in path:
        assert index is not None
        choice = tree[index].choices[option]
        actions.append(choice.action)
        index = choice.next
    assert index is None
    assert expected in " ".join(actions)


def test_guide_adapts_to_lean_rule_parameters() -> None:
    """Mutating Lean rule slots beyond the initial 4 must update guide text cleanly."""
    from formal.book.compiler import compute_spans, load

    book = load()
    alt_holders = RC3 | {"holders": "any", "delegated": "no"}
    tree_h = guide(alt_holders, spans=compute_spans(book, alt_holders, rc3_layout=False))
    step4 = " ".join(c.condition + " " + c.action for c in tree_h[3].choices)
    assert "any necessary rightsholder" in step4.lower()
    assert "authorized representative" not in tree_h[3].choices[0].condition.lower()

    alt_election = RC3 | {"election": "unconditional", "omitted": "later"}
    tree_e = guide(alt_election, spans=compute_spans(book, alt_election, rc3_layout=False))
    step9 = " ".join(c.condition + " " + c.action for c in tree_e[8].choices)
    assert "regardless of any conflict" in step9.lower()
    step10 = " ".join(c.condition + " " + c.action for c in tree_e[9].choices)
    assert "later canonical version" in step10.lower()


def test_guide_resolves_clause_lines_dynamically_from_spans() -> None:
    """Changing front-matter line count must shift guide section links automatically."""
    from dataclasses import replace

    from formal.book.compiler import compute_spans, load

    book = load()
    base_spans = compute_spans(book, RC3)
    shifted_book = [
        replace(n, body="\n\n\n\n\n" + n.body) if n.key == "logo" else n for n in book
    ]
    shifted_spans = compute_spans(shifted_book, RC3, rc3_layout=False)

    base_tree = guide(RC3, spans=base_spans)
    shifted_tree = guide(RC3, spans=shifted_spans)
    assert shifted_tree[0].start == base_tree[0].start + 5
    assert shifted_tree[0].end == base_tree[0].end + 5
    assert all(step.clause_ids for step in base_tree)


def test_guide_agrees_with_scenarios_a_through_h() -> None:
    """Every canonical scenario A–H in Scenarios.lean must agree with the decision guide."""
    from formal.book.guide import SCENARIO_PATHS, walk_path

    tree = guide(RC3)
    assert set(SCENARIO_PATHS) == {"A", "B", "C", "D", "E", "F", "G", "H"}
    for case, (path, expected_verdict, expected_phrase) in SCENARIO_PATHS.items():
        outcome = walk_path(tree, path)
        assert outcome.verdict == expected_verdict, f"Scenario {case} verdict mismatch"
        assert expected_phrase.lower() in outcome.summary.lower(), (
            f"Scenario {case} missing {expected_phrase!r}"
        )

