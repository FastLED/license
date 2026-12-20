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
    for name, choices in WORDS.items():
        with pytest.raises(ValueError):
            guide(RC3 | {name: list(choices)[1]})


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
