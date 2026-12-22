"""Closed English vocabulary for RC3. The alternate readings are negative controls."""

import re
from dataclasses import dataclass
from enum import StrEnum

WORDS = {
    "control": {"greater": "more than", "inclusive": "at least"},
    "ownership": {"50": "fifty percent (50%)", "51": "fifty-one percent (51%)"},
    "grant": {"inclusive": "on the date", "strict": "after the date"},
    "patent_removed": {"removed": "has removed", "retained": "has retained"},
    "patent_combo": {"except": "except as part of", "even": "even as part of"},
    "patent_absent": {"absent": "in the absence of", "present": "only in the presence of"},
    "track": {"copyright": "only; neither is a", "both": "and Section 2.1(b); each is a"},
    "source_restrict": {"may_not": "may not", "may": "may"},
    "source": {"3.1": "Section 3.1", "3.4": "Section 3.4"},
    "charge": {"inclusive": "no more", "strict": "less"},
    "exec_rights": {
        "prohibit": "does not attempt to limit or alter",
        "may": "may limit or alter",
    },
    "notice_alter": {"may_not": "may not", "may": "may"},
    "impossibility_nda": {"is_not": "is not a", "is": "is a"},
    "notice": {"60": "sixty (60) days", "61": "sixty-one (61) days"},
    "cure": {"30": "thirty (30) days", "31": "thirty-one (31) days"},
    "repeat_writing": {"unless": "unless", "even_if": "even if"},
    "patent_defenses": {
        "excluding": "excluding declaratory judgment actions",
        "including": "including declaratory judgment actions",
    },
    "patent_scope_term": {
        "all": "any and all Contributors",
        "sued_only": "only the sued Contributor",
    },
    "survival": {"strict": "prior to termination", "inclusive": "on or prior to termination"},
    "omitted": {"received": "this version only", "later": "any later canonical version"},
    "incompat_attach": {"must": "must", "may": "may"},
    "service_material": {"material": "Materially Enables", "touches": "merely touches"},
    "internal_material": {"material": "Materially Enables", "touches": "merely touches"},
    "funding_material": {"material": "Materially Enables", "touches": "merely touches"},
    "exclusions_polarity": {"are_not": "are not", "are": "are"},
    "cond_polarity": {"only_if": "only if", "if": "if"},
    "boundary": {"inclusive": "on or before", "strict": "before"},
    "choice": {"earliest": "earliest", "latest": "latest"},
    "route": {"11.3(c)": "Section 11.3(c)", "11.3(g)": "Section 11.3(g)"},
    "fork": {"exact": "that identifies the exact", "optional": "that may identify the exact"},
    "patch_desc": {
        "required": "together with a short description",
        "optional": "without needing any description",
    },
    "fallback_guard": {"forbids": "does not permit", "permits": "permits"},
    "withdraw_prohibit": {"must_not": "must not", "may": "may"},
    "interference": {"30": "thirty (30) days", "31": "thirty-one (31) days"},
    "holders": {"all": "every", "any": "any"},
    "delegated": {
        "yes": ", or by a person or entity authorized to grant that permission",
        "no": "",
    },
    "election": {
        "conflict": "wherever its terms conflict with",
        "unconditional": "regardless of any conflict with",
    },
    "inclusion": {"required": "must include", "optional": "may include"},
    "agent": {"guidance": "is not", "binding": "is"},
    "agent_confirm": {
        "must": "must ask its operator",
        "optional": "need not ask its operator",
    },
    "agent_secrets": {"avoid": "avoid publishing", "publish": "freely publish"},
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
