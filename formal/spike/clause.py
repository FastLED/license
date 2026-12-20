"""A closed grammar for the experimental, non-operative §11.3(a) condition."""

import re
from dataclasses import dataclass

HEAD = (
    "For each version of Modified Covered Software, You may use, reproduce, modify, "
    "or distribute that version in connection with a Monetization Event only if "
    "its complete Compliance Source is Publicly Available through a mechanism in "
    "Section 11.3(c)"
)
TAIL = (
    "Monetization Event for that version. Determine the date in the time zone "
    "of Your principal place of business. "
    "Compare calendar dates only, regardless of the order of events within a day."
)
BOUNDARIES = {"inclusive": "on or before", "strict": "before"}


@dataclass(frozen=True)
class Rule:
    choice: str
    boundary: str

    def __post_init__(self) -> None:
        if self.choice not in ("earliest", "latest") or self.boundary not in BOUNDARIES:
            raise ValueError(f"unsupported deadline {self}")


def render(rule: Rule) -> str:
    return f"{HEAD} {BOUNDARIES[rule.boundary]} the date of the {rule.choice} {TAIL}"


def parse(text: str) -> Rule:
    """Consume the sentence alone. Locations are zero-based character offsets."""
    tokens = iter(re.finditer(r"\S+", text))

    def take(*allowed: str) -> str:
        token = next(tokens, None)
        if token is None or token.group() not in allowed:
            offset = token.start() if token else len(text)
            raise ValueError(f"offset {offset}: expected {' or '.join(allowed)}")
        return token.group()

    def literal(phrase: str) -> None:
        for word in phrase.split():
            take(word)

    literal(HEAD)
    boundary = "strict"
    if take("on", "before") == "on":
        literal("or before")
        boundary = "inclusive"
    literal("the date of the")
    choice = take("earliest", "latest")
    literal(TAIL)
    if extra := next(tokens, None):
        raise ValueError(f"offset {extra.start()}: unexpected trailing text")
    return Rule(choice, boundary)
