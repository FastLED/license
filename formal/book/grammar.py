"""Closed English vocabulary for RC3. The alternate readings are negative controls."""

import re
from dataclasses import dataclass
from enum import StrEnum

WORDS = {
    "control": {"greater": "more than", "inclusive": "at least"},
    "ownership": {"50": "fifty percent (50%)", "51": "fifty-one percent (51%)"},
    "grant": {"inclusive": "on the date", "strict": "after the date"},
    "track": {"copyright": "only; neither is a", "both": "and Section 2.1(b); each is a"},
    "source": {"3.1": "Section 3.1", "3.4": "Section 3.4"},
    "charge": {"inclusive": "no more", "strict": "less"},
    "notice": {"60": "sixty (60) days", "61": "sixty-one (61) days"},
    "cure": {"30": "thirty (30) days", "31": "thirty-one (31) days"},
    "survival": {"strict": "prior to termination", "inclusive": "on or prior to termination"},
    "omitted": {"received": "this version only", "later": "any later canonical version"},
    "boundary": {"inclusive": "on or before", "strict": "before"},
    "choice": {"earliest": "earliest", "latest": "latest"},
    "route": {"11.3(c)": "Section 11.3(c)", "11.3(g)": "Section 11.3(g)"},
    "fork": {"exact": "that identifies the exact", "optional": "that may identify the exact"},
    "interference": {"30": "thirty (30) days", "31": "thirty-one (31) days"},
    "holders": {"all": "every", "any": "any"},
    "delegated": {
        "yes": ", or by a person or entity authorized to grant that\n    permission",
        "no": "",
    },
    "election": {
        "conflict": "wherever its terms conflict with",
        "unconditional": "regardless of any conflict with",
    },
    "inclusion": {"required": "must include", "optional": "may include"},
    "agent": {"guidance": "is not", "binding": "is"},
}


class Role(StrEnum):
    FRONT = "front"
    GUIDE = "guide"
    TITLE = "title"
    DEFINITION = "definition"
    TERM = "term"
    PROSE = "prose"
    NOTICE = "notice"


class Kind(StrEnum):
    LITERAL = "literal"
    ACTOR = "actor"
    MODAL = "modal"
    ACTION = "action"
    SCOPE = "scope"
    WHEN = "when"
    EXCEPT = "except"
    RULE = "rule"
    REF = "ref"


@dataclass(frozen=True)
class Part:
    kind: Kind
    value: str


@dataclass(frozen=True)
class Node:
    key: str
    role: Role
    body: str
    source: str


VOCAB = {
    Kind.ACTOR: {
        "licensee": "You",
        "possessive": "Your",
        "contributor": "Contributor",
        "recipient": "recipient",
        "agent": "agent",
        "operator": "operator",
    },
    Kind.MODAL: {
        "prohibit": "must not",
        "withhold": "may not",
        "require": "must",
        "permit": "may",
        "recommend": "should",
        "shall": "shall",
        "necessary": "only if",
    },
    Kind.ACTION: {
        "distribute": "distribute",
        "modify": "modify",
        "publish": "publish",
        "reproduce": "reproduce",
        "use": "use",
        "include": "include",
        "preserve": "preserve",
    },
    Kind.SCOPE: {
        "covered": "Covered Software",
        "modified": "Modified Covered Software",
        "larger": "Larger Work",
        "version": "that version",
    },
    Kind.WHEN: {
        "within": "within",
        "before": "before",
        "after": "after",
        "when": "when",
        "until": "until",
    },
    Kind.EXCEPT: {
        "unless": "unless",
        "except": "except",
        "initial": "Except",
        "subject": "subject to",
        "otherwise": "otherwise",
    },
}

TOKEN = re.compile(r"\{\{([a-z]+):([^{}]+)\}\}")


def parts(node: Node) -> list[Part]:
    result: list[Part] = []
    pos = 0
    for match in TOKEN.finditer(node.body):
        result.append(Part(Kind.LITERAL, node.body[pos : match.start()]))
        kind, value = Kind(match[1]), match[2]
        if kind in VOCAB:
            if value not in VOCAB[kind]:
                raise ValueError(f"{node.key}: unknown {kind} {value}")
            value = VOCAB[kind][value]
        elif kind == Kind.RULE:
            if value not in WORDS:
                raise ValueError(f"{node.key}: unknown rule {value}")
        elif kind != Kind.REF:
            raise ValueError(f"{node.key}: unsupported token {kind}")
        result.append(Part(kind, value))
        pos = match.end()
    result.append(Part(Kind.LITERAL, node.body[pos:]))
    if any("{{" in p.value or "}}" in p.value for p in result):
        raise ValueError(f"{node.key}: invalid production")
    return result
