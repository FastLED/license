"""Render structured productions, then audit against the frozen RC3 oracle."""

import hashlib
import json
import re
from collections.abc import Iterator, Sequence
from pathlib import Path
from typing import cast

from formal.book.grammar import WORDS, Kind, Node, Role, parts
from formal.book.trace import TERMS, definitions, evidence

ROOT = Path("formal/book")
GROUPS = ("grants", "distribution", "general", "reciprocity", "supplement", "exhibits")
PIN = "c46471504fd976d1e3693506d13b1d8c3bc25dca94c333736cb431b647692d67"
COMMIT = "6eceaa2b65dd138b94145e0eee74c25a917acc60"


def digest(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def load(groups: Sequence[str] = GROUPS) -> list[Node]:
    book: list[Node] = []
    for group in groups:
        path = ROOT / f"{group}.jsonl"
        for i, row in enumerate(path.read_text(encoding="utf8").splitlines(), 1):
            key, role, body = cast(list[str], json.loads(row))
            if not body or not key:
                raise ValueError(f"empty production at {path}:{i}")
            book.append(Node(key, Role(role), body, f"{group}.jsonl#L{i}"))
    return book


def pieces(n: Node, keys: set[str]) -> Iterator[tuple[Kind, str]]:
    if n.key == "logo":
        # Preserve the historical ASCII-art padding, including the wide last row.
        for i, line in enumerate(n.body.splitlines(), 1):
            width = 259 if i == 28 else 146 if 2 <= i <= 27 else 0
            yield Kind.LITERAL, line.ljust(width) + "\n"
        return
    for token in parts(n):
        if token.kind == Kind.REF and token.value not in keys:
            raise ValueError(f"unknown target {token.value}")
        yield token.kind, token.value


def render(n: Node, keys: set[str], rules: dict[str, str]) -> str:
    return "".join(
        WORDS[word][rules[word]] if kind == Kind.RULE else word for kind, word in pieces(n, keys)
    )


def preview(group: str, rules: dict[str, str]) -> str:
    if group not in GROUPS:
        raise ValueError("unknown group")
    keys = {row.split("\t")[0] for row in (ROOT / "index.tsv").read_text().splitlines()}
    return "INCOMPLETE PREVIEW — NOT A LICENSE\n" + "".join(
        render(n, keys, rules) for n in load([group])
    )


def assemble(book: list[Node], rules: dict[str, str]) -> str:
    if rules.keys() != WORDS.keys():
        raise ValueError("missing or unknown rule")
    keys = {n.key for n in book}
    if len(keys) != len(book):
        raise ValueError("duplicate identifier")
    used = [p.value for n in book for p in parts(n) if p.kind == Kind.RULE]
    if used != list(WORDS):
        raise ValueError("wrong order or missing rule")
    return "".join(render(n, keys, rules) for n in book)


def recover(book: list[Node], text: str) -> dict[str, str]:
    """Consume the complete document with the grammar, without the Lean export."""
    position = 0
    recovered: dict[str, str] = {}
    keys = {n.key for n in book}
    for kind, word in (part for n in book for part in pieces(n, keys)):
        if kind == Kind.RULE:
            for key, phrase in WORDS[word].items():
                if text.startswith(phrase, position):
                    recovered[word] = key
                    position += len(phrase)
                    break
            else:
                raise ValueError(f"unsupported {word} at {position}")
        elif text.startswith(word, position):
            position += len(word)
        else:
            raise ValueError(f"unexpected {kind} at {position}")
    if position != len(text) or list(recovered) != list(WORDS):
        raise ValueError("incomplete recovery or trailing text")
    return recovered


NUMBER = r"\d+(?:\.\d+)?(?:\([a-z]+\))*"
REFERENCE = re.compile(
    rf"\bSections? ({NUMBER}(?:(?:, |,? and | or | through ){NUMBER})*)"
    r"|\bExhibit ([ABC])\b"
)


def references(key: str, text: str) -> list[str]:
    refs: list[str] = []
    if "Exhibits" in text:
        refs.extend(["A", "B", "C"])
    for match in REFERENCE.finditer(" ".join(text.split())):
        if match[2]:
            if key != match[2]:
                refs.append(match[2])
        else:
            targets = re.findall(NUMBER, match[1])
            if " through " in match[1]:
                targets = [str(i) for i in range(int(targets[0]), int(targets[-1]) + 1)]
            for target in targets:
                refs.append("MPL-10.3" if key == "origin" and target == "10.3" else target)
    return list(dict.fromkeys(refs))


def audit(book: list[Node], text: str) -> list[str]:
    """Audit source ownership and exact spans, including whitespace and inline lists."""
    baseline = Path("LICENSE").read_bytes().decode()
    if digest(baseline) != PIN:
        raise ValueError("RC3 baseline hash mismatch")
    keys = {n.key for n in book}
    if len(keys) != len(book):
        raise ValueError("duplicate ID")
    rows: list[str] = []
    readings = recover(book, text)
    if set(TERMS.values()) - keys:
        raise ValueError("missing definition")
    start = 0
    for node, entry in zip(book, (ROOT / "index.tsv").read_text().splitlines(), strict=True):
        key, group, role, first, stop, sha, fields = entry.split("\t")
        end = int(stop)
        if (node.key, node.role, node.source.split(".")[0]) != (key, role, group):
            raise ValueError(f"unexpected unit at {key}")
        if int(first) != start or end <= start or digest(baseline[start:end]) != sha:
            raise ValueError(f"gap, overlap or stale span at {key}")
        unit = text[start:end]
        if render(node, keys, readings) != unit:
            raise ValueError(f"incorrect span ownership at {key}")
        if unit != baseline[start:end]:
            raise ValueError(f"RC3 difference at {key}")
        for term, owner in TERMS.items():
            if owner == key and f'"{term}"' not in unit:
                raise ValueError(f"missing definition for {term}")
        refs = references(key, unit)
        if set(refs) - keys - {"MPL-10.3"}:
            raise ValueError(f"dangling reference in {key}: {refs}")
        slots = [p.value for p in parts(node) if p.kind == Kind.RULE]
        if (",".join(slots) or "-") != fields:
            raise ValueError(f"wrong rule placement at {key}")
        line = text.count("\n", 0, start) + 1
        last = text.count("\n", 0, end - 1) + 1
        span = f"L{line}-L{last}"
        rows.append(
            f"| [{key}](LICENSE#{span}) | [{group}](../formal/book/{node.source}) | "
            f"{role} | {', '.join(slots) or '—'} | {', '.join(refs) or '—'} |"
            f" {definitions(unit)} | {evidence(node)} |"
        )
        start = end
    if start != len(baseline) or start != len(text):
        raise ValueError("unowned source or output")
    return rows


def verify(book: list[Node], text: str) -> int:
    return len(audit(book, text))


def write_or_check(path: Path, text: str, write: bool) -> None:
    if write:
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_bytes(text.encode())
    elif not path.is_file() or path.read_bytes() != text.encode():
        raise ValueError(f"{path} missing or stale. Run uv run python -m formal.generate --write")
