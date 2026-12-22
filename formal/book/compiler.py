"""Render structured multiline clause sources and audit structure & RC3 compatibility."""

import hashlib
import re
from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from pathlib import Path

from formal.book.grammar import WORDS, Kind, Node, Role, parts
from formal.book.layout import format_rc3_logo, format_rc3_rule
from formal.book.trace import TERMS, definitions, evidence

ROOT = Path("formal/book")
GROUPS = ("grants", "distribution", "general", "reciprocity", "supplement", "exhibits")
PIN = "c46471504fd976d1e3693506d13b1d8c3bc25dca94c333736cb431b647692d67"
COMMIT = "6eceaa2b65dd138b94145e0eee74c25a917acc60"

CLAUSE_HEADER = re.compile(r"^## \[([^\]]+)\]\s+(\S+)(?:\s+(\S+))?$")
JOIN_SUFFIX = {"blank": "\n\n", "line": "\n", "inline": " "}


@dataclass(frozen=True)
class Span:
    key: str
    group: str
    role: Role
    start: int
    end: int
    start_line: int
    end_line: int
    text: str
    sha256: str


def digest(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def parse_clause_file(path: Path, group: str) -> list[Node]:
    """Parse a multiline Markdown clause file with strict unit-ID + line diagnostics."""
    lines = path.read_text(encoding="utf8").splitlines()
    nodes: list[Node] = []
    seen: set[str] = set()
    current_key: str | None = None
    current_role: Role | None = None
    current_join = "blank"
    current_line = 0
    body_lines: list[str] = []

    def flush() -> None:
        if current_key is None or current_role is None:
            return
        trimmed = list(body_lines)
        while trimmed and trimmed[-1] == "":
            trimmed.pop()
        if not trimmed:
            raise ValueError(f"empty clause body for {current_key} at {path.name}:{current_line}")
        body = "\n".join(trimmed) + JOIN_SUFFIX[current_join]
        nodes.append(Node(current_key, current_role, body, f"clauses/{group}.md#L{current_line}"))

    for line_no, raw in enumerate(lines, 1):
        if raw.startswith("## "):
            match = CLAUSE_HEADER.match(raw)
            if not match:
                raise ValueError(f"malformed clause header at {path.name}:{line_no}: {raw!r}")
            flush()
            key, role_name, join_name = match[1].strip(), match[2], match[3] or "blank"
            if not key:
                raise ValueError(f"empty clause ID at {path.name}:{line_no}")
            if key in seen:
                raise ValueError(f"duplicate clause ID {key} at {path.name}:{line_no}")
            try:
                role = Role(role_name)
            except ValueError as err:
                raise ValueError(
                    f"unknown role {role_name!r} for {key} at {path.name}:{line_no}"
                ) from err
            if join_name not in JOIN_SUFFIX:
                raise ValueError(
                    f"unknown join {join_name!r} for {key} at {path.name}:{line_no}"
                )
            seen.add(key)
            current_key, current_role, current_join, current_line = key, role, join_name, line_no
            body_lines = []
        elif current_key is None:
            stripped = raw.strip()
            if not stripped or (stripped.startswith("<!--") and stripped.endswith("-->")):
                continue
            raise ValueError(f"unexpected content before first clause at {path.name}:{line_no}")
        else:
            body_lines.append(raw)

    flush()
    if not nodes:
        raise ValueError(f"no clauses found in {path.name}")
    return nodes


def load(groups: Sequence[str] = GROUPS, clauses_dir: Path | None = None) -> list[Node]:
    base = clauses_dir if clauses_dir is not None else ROOT / "clauses"
    book: list[Node] = []
    for group in groups:
        book.extend(parse_clause_file(base / f"{group}.md", group))
    return book


def pieces(n: Node, keys: set[str], rc3_layout: bool = True) -> Iterator[tuple[Kind, str]]:
    if n.key == "logo":
        yield Kind.LITERAL, format_rc3_logo(n.body) if rc3_layout else n.body
        return
    for token in parts(n):
        if token.kind == Kind.REF and token.value not in keys:
            raise ValueError(
                f"unknown target {token.value} referenced in clause {n.key} ({n.source})"
            )
        yield token.kind, token.value


def render(n: Node, keys: set[str], rules: dict[str, str], rc3_layout: bool = True) -> str:
    rendered: list[str] = []
    for kind, word in pieces(n, keys, rc3_layout=rc3_layout):
        if kind == Kind.RULE:
            phrase = WORDS[word][rules[word]]
            rendered.append(format_rc3_rule(n.key, word, phrase) if rc3_layout else phrase)
        else:
            rendered.append(word)
    return "".join(rendered)


def preview(group: str, rules: dict[str, str], rc3_layout: bool = True) -> str:
    if group not in GROUPS:
        raise ValueError(f"unknown group {group!r}")
    keys = {row.split("\t")[0] for row in (ROOT / "inventory.tsv").read_text().splitlines()}
    return "INCOMPLETE PREVIEW — NOT A LICENSE\n" + "".join(
        render(n, keys, rules, rc3_layout=rc3_layout) for n in load([group])
    )


def assemble(book: list[Node], rules: dict[str, str], rc3_layout: bool = True) -> str:
    if rules.keys() != WORDS.keys():
        raise ValueError("missing or unknown rule")
    keys = {n.key for n in book}
    if len(keys) != len(book):
        raise ValueError("duplicate identifier")
    used = [p.value for n in book for p in parts(n) if p.kind == Kind.RULE]
    if used != list(WORDS):
        raise ValueError("wrong order or missing rule")
    return "".join(render(n, keys, rules, rc3_layout=rc3_layout) for n in book)


def compute_spans(book: list[Node], rules: dict[str, str], rc3_layout: bool = True) -> list[Span]:
    """Compute half-open character spans and 1-based line ranges dynamically from the book."""
    keys = {n.key for n in book}
    spans: list[Span] = []
    start = 0
    line = 1
    for node in book:
        unit = render(node, keys, rules, rc3_layout=rc3_layout)
        end = start + len(unit)
        newlines = unit.count("\n")
        end_line = line + (newlines - 1 if unit.endswith("\n") and newlines > 0 else newlines)
        group = Path(node.source.split("#")[0]).stem
        spans.append(
            Span(
                key=node.key,
                group=group,
                role=node.role,
                start=start,
                end=end,
                start_line=line,
                end_line=end_line,
                text=unit,
                sha256=digest(unit),
            )
        )
        start = end
        line += newlines
    return spans


def recover(book: list[Node], text: str, rc3_layout: bool = True) -> dict[str, str]:
    """Consume the complete document with the grammar, without the Lean export."""
    position = 0
    recovered: dict[str, str] = {}
    keys = {n.key for n in book}
    for node in book:
        for kind, word in pieces(node, keys, rc3_layout=rc3_layout):
            if kind == Kind.RULE:
                candidates = sorted(
                    (
                        (
                            key,
                            format_rc3_rule(node.key, word, raw_phrase)
                            if rc3_layout
                            else raw_phrase,
                        )
                        for key, raw_phrase in WORDS[word].items()
                    ),
                    key=lambda item: len(item[1]),
                    reverse=True,
                )
                for key, phrase in candidates:
                    if text.startswith(phrase, position):
                        recovered[word] = key
                        position += len(phrase)
                        break
                else:
                    found = text[position : position + 40]
                    raise ValueError(
                        f"unsupported rule {word!r} in clause {node.key} ({node.source}) "
                        f"near {found!r}"
                    )
            elif text.startswith(word, position):
                position += len(word)
            else:
                found = text[position : position + 40]
                raise ValueError(
                    f"unexpected {kind} in clause {node.key} ({node.source}): "
                    f"expected {word[:40]!r}, found {found!r}"
                )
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


def verify_structure(
    book: list[Node], text: str, rules: dict[str, str], rc3_layout: bool = True
) -> int:
    """Verify structural integrity of any edition without relying on fixed byte offsets."""
    keys = {n.key for n in book}
    if len(keys) != len(book):
        raise ValueError("duplicate ID")
    readings = recover(book, text, rc3_layout=rc3_layout)
    if readings != rules:
        raise ValueError("recovered rules do not match expected rules")
    if set(TERMS.values()) - keys:
        raise ValueError("missing definition unit")
    spans = compute_spans(book, readings, rc3_layout=rc3_layout)
    if not spans or spans[-1].end != len(text):
        raise ValueError("unowned source or output")
    for node, span in zip(book, spans, strict=True):
        if text[span.start : span.end] != span.text:
            raise ValueError(f"incorrect span ownership at {node.key}")
        for term, owner in TERMS.items():
            if owner == node.key and f'"{term}"' not in span.text:
                raise ValueError(f"missing definition for {term} in {node.key}")
        refs = references(node.key, span.text)
        if set(refs) - keys - {"MPL-10.3"}:
            raise ValueError(f"dangling reference in {node.key}: {refs}")
    return len(spans)


def audit(book: list[Node], text: str) -> list[str]:
    """Audit semantic inventory, per-unit RC3 digest ownership, and frozen RC3 byte equality."""
    baseline = Path("LICENSE").read_bytes().decode()
    if digest(baseline) != PIN:
        raise ValueError("RC3 baseline hash mismatch")
    keys = {n.key for n in book}
    if len(keys) != len(book):
        raise ValueError("duplicate ID")
    readings = recover(book, text, rc3_layout=True)
    if set(TERMS.values()) - keys:
        raise ValueError("missing definition")
    spans = compute_spans(book, readings, rc3_layout=True)
    inventory = (ROOT / "inventory.tsv").read_text(encoding="utf8").splitlines()
    golden = dict(
        row.split("\t") for row in (ROOT / "rc3_golden.tsv").read_text(encoding="utf8").splitlines()
    )
    rows: list[str] = []
    for node, span, entry in zip(book, spans, inventory, strict=True):
        key, group, role, fields = entry.split("\t")
        if (node.key, node.role, span.group) != (key, role, group):
            raise ValueError(f"unexpected unit at {key}")
        expected_sha = golden.get(key)
        if expected_sha is None or span.sha256 != expected_sha:
            raise ValueError(f"incorrect span ownership or RC3 digest mismatch at {key}")
        unit = text[span.start : span.end]
        if unit != span.text or unit != baseline[span.start : span.end]:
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
        line_range = f"L{span.start_line}-L{span.end_line}"
        rows.append(
            f"| [{key}](LICENSE#{line_range}) | [{group}](../formal/book/{node.source}) | "
            f"{role} | {', '.join(slots) or '—'} | {', '.join(refs) or '—'} |"
            f" {definitions(unit)} | {evidence(node)} |"
        )
    if not spans or spans[-1].end != len(baseline) or spans[-1].end != len(text):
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
