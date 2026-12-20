"""Index definition dependencies and link units to the maintained evidence table."""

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
# Use the most specific prefix, including the numbered list items.
EVIDENCE: dict[str, int] = dict(
    zip(
        """1.1 1.2 1.3 1.4 1.5 1.6 1.7 1.8 1.9 1.10 1.11 1.12 1.13 1.14
    2.1 2.2 2.3 2.4 2.5 2.6 2.7 3.1 3.2 3.3 3.4 3.5 4 5.1 5.2 5.3 6 7 8 9
    10.1 10.2 10.3 10.4 11.1.upstream 11.1.official 11.1.modified 11.1.source
    11.1.material 11.1 11.1.exclusions 11.1.public 11.2 11.3(a) 11.3(b) 11.3(c)
    11.3(d) 11.3(e) 11.3(f) 11.3(g) 11.3(h) 11.4 11.5 11.6 11.7(a) 11.7(b)
    11.7(c) A B C""".split(),
        range(22, 86),
        strict=True,
    )
)
EVIDENCE.update(dict.fromkeys(["11.1(i)", "11.1(ii)", "11.1(iii)", "11.1.transfers"], 66))


def definitions(text: str) -> str:
    found = TERM.findall(" ".join(text.replace("*", " ").split()))
    keys = dict.fromkeys(TERMS["Modifications" if t == "Modification" else t] for t in found)
    return ", ".join(keys) or "—"


def evidence(node: Node) -> str:
    if node.role in (Role.FRONT, Role.GUIDE, Role.TITLE):
        return "informational" if node.role == Role.GUIDE else "layout/text"
    key = max((prefix for prefix in EVIDENCE if node.key.startswith(prefix)), key=len)
    line = EVIDENCE[key]
    if line in (29, 40, 52, 53, 54, 58, 78):
        label = "prose"
    elif line in (42, 48, 49, 65, 68, 69, 72, 73, 75, 79):
        label = "input/review"
    else:
        label = "projection"
    return f"[{label}](../formal/coverage.md#L{line})"
