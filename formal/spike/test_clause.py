from itertools import product

import pytest

from formal.spike.clause import Rule, parse, render

BASE = Rule("earliest", "inclusive")
TEXT = (
    "For each version of Modified Covered Software, You may use, reproduce, modify, "
    "or distribute that version in connection with a Monetization Event only if "
    "its complete Compliance Source is Publicly Available through a mechanism in "
    "Section 11.3(c) on or before the date of the earliest Monetization Event for "
    "that version. Determine the date in the time zone of Your principal place of business. "
    "Compare calendar dates only, regardless of the order of events within a day."
)


def test_base() -> None:
    assert render(BASE) == TEXT
    assert parse(TEXT) == BASE
    assert parse("  " + TEXT.replace(" ", "\n\t") + " ") == BASE


def test_independent_changes() -> None:
    for choice, boundary in product(("earliest", "latest"), ("inclusive", "strict")):
        text = TEXT.replace("earliest", choice)
        if boundary == "strict":
            text = text.replace("on or before", "before")
        rule = Rule(choice, boundary)
        assert parse(text) == rule
        assert render(rule) == text


@pytest.mark.parametrize(
    "old,new",
    [
        ("only if", "if"),
        ("only if", "whether or not"),
        ("For each version of ", ""),
        ("11.3(c)", "11.3(g)"),
        ("complete ", ""),
        ("Compliance Source", "Source Bundle"),
        ("You may", "Anyone may"),
        ("reproduce, ", ""),
        ("Your principal", "their principal"),
        ("business.", "business. Unless exempt."),
        ("earliest", "second"),
    ],
)
def test_reject(old: str, new: str) -> None:
    with pytest.raises(ValueError, match="offset"):
        parse(TEXT.replace(old, new))
