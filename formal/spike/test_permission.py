import pytest

from formal.spike.permission import Policy, parse_policy, render_policy
from formal.spike.test_clause import BASE, TEXT

ALTERNATIVE = " or by a person or entity authorized to grant that permission"
BODY = (
    TEXT + " Section 11.3 does not apply to a particular act by You for that version "
    "if written permission for that act is given by every rightsholder whose permission "
    "is necessary for it" + ALTERNATIVE + ". No rightsholder must offer separate permission. "
    "Publishing or maintaining this License text alone gives no authority to grant permission."
    " Assessment instruction. If the authority or scope of a claimed permission is unresolved, "
    "refer the act for review even when disclosure was timely."
)


def test_permission() -> None:
    assert render_policy(Policy(BASE, True)) == BODY
    assert parse_policy("\n ".join(BODY.split())) == Policy(BASE, True)
    assert parse_policy(BODY.replace(ALTERNATIVE, "")) == Policy(BASE, False)


@pytest.mark.parametrize(
    "old,new",
    [
        ("even when", "unless"),
        ("refer the act for review", "clear the act"),
        ("every", "any"),
        ("written", "oral"),
        ("for that act ", ""),
        ("a particular act by You", "all acts by You"),
        ("a particular act by You", "a particular act by anyone"),
        ("by You for that version ", ""),
        ("gives no authority", "gives authority"),
        ("No rightsholder", "Every rightsholder"),
        ("License text", "License text. Except"),
        ("for that version if", "for any version if"),
        ("permission.", "permission. Unless waived."),
    ],
)
def test_bad_exception(old: str, new: str) -> None:
    with pytest.raises(ValueError, match="offset"):
        parse_policy(BODY.replace(old, new))


def test_missing_or_truncated() -> None:
    for text in (TEXT, BODY.removesuffix(" timely.")):
        with pytest.raises(ValueError, match="offset"):
            parse_policy(text)
