"""Index definition dependencies and link units to their Lean verification modules."""

import re

from formal.book.grammar import Node, Role

TERMS = {
    "Contributor": "1.1",
    "Contributor Version": "1.2",
    "Contribution": "1.3",
    "Covered Software": "1.4",
    "Incompatible With Secondary Licenses": "1.5",
    "Executable Form": "1.6",
    "Larger Work": "1.7",
    "License": "1.8",
    "Licensable": "1.9",
    "Modifications": "1.10",
    "Patent Claims": "1.11",
    "Secondary License": "1.12",
    "Source Code Form": "1.13",
    "You": "1.14",
    "Your": "1.14",
    "Upstream Repository": "11.1.upstream",
    "Official Reporting Location": "11.1.official",
    "Modified Covered Software": "11.1.modified",
    "Compliance Source": "11.1.source",
    "Materially Enables": "11.1.material",
    "Monetization Event": "11.1.event",
    "Publicly Available": "11.1.public",
}
TERM = re.compile(r"\b(" + "|".join(sorted(TERMS, key=len, reverse=True)) + r"|Modification)s?\b")

PROSE_PREFIXES = frozenset({"1.8", "2.5", "6", "7", "8", "9", "10.3", "11.5"})
INPUT_REVIEW_PREFIXES = frozenset(
    {
        "2.7",
        "4",
        "5.1",
        "11.1.material",
        "11.1.exclusions",
        "11.1(i)",
        "11.1(ii)",
        "11.1(iii)",
        "11.1.transfers",
        "11.2",
        "11.3(a)",
        "11.3(d)",
        "11.3(e)",
        "11.3(g)",
        "11.6",
    }
)
MODULE_MAP: tuple[tuple[str, str], ...] = (
    ("11.7", "../formal/Notice.lean"),
    ("C", "../formal/Notice.lean"),
    ("11.4", "../formal/Grants.lean"),
    ("11.", "../formal/Reciprocity.lean"),
    ("10.", "../formal/Grants.lean"),
    ("5.", "../formal/Remedies.lean"),
    ("4", "../formal/Distribution.lean"),
    ("3.", "../formal/Distribution.lean"),
    ("2.", "../formal/Grants.lean"),
    ("1.", "../formal/Grants.lean"),
    ("A", "../formal/Grants.lean"),
    ("B", "../formal/Grants.lean"),
)


def definitions(text: str) -> str:
    found = TERM.findall(" ".join(text.replace("*", " ").split()))
    keys = dict.fromkeys(TERMS["Modifications" if t == "Modification" else t] for t in found)
    return ", ".join(keys) or "—"


def _target_module(unit_key: str) -> str:
    for prefix, mod in MODULE_MAP:
        if unit_key.startswith(prefix):
            return mod
    return "../formal/book/PROOFS.md"


def evidence(node: Node) -> str:
    if node.role in (Role.FRONT, Role.GUIDE, Role.TITLE):
        return "informational" if node.role == Role.GUIDE else "layout/text"
    if any(node.key.startswith(p) for p in PROSE_PREFIXES):
        label = "prose"
    elif any(node.key.startswith(p) for p in INPUT_REVIEW_PREFIXES):
        label = "input/review"
    else:
        label = "projection"
    return f"[{label}]({_target_module(node.key)})"
