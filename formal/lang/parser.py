"""Lexer, recursive-descent parser, and pretty-printer for the .flaw legal language."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from formal.lang.ast import ClauseDecl, ClauseKind, FieldValue, Program, SourceSpan


class ParseError(ValueError):
    """Syntax error with exact file:line:column location."""


@dataclass(frozen=True)
class Token:
    kind: str  # IDENT, STRING, INT, SECTION, LBRACE, RBRACE, LBRACK, RBRACK, COLON, SEMI, COMMA
    value: str
    line: int
    column: int


def tokenize(source: str, filename: str = "<input>") -> list[Token]:
    tokens: list[Token] = []
    i = 0
    line = 1
    col = 1
    n = len(source)

    while i < n:
        ch = source[i]
        if ch in " \t\r":
            i += 1
            col += 1
            continue
        if ch == "\n":
            i += 1
            line += 1
            col = 1
            continue
        if ch == "#" or (ch == "/" and i + 1 < n and source[i + 1] == "/"):
            while i < n and source[i] != "\n":
                i += 1
                col += 1
            continue
        start_col = col
        if ch in "{}[]:;,":
            kinds = {
                "{": "LBRACE",
                "}": "RBRACE",
                "[": "LBRACK",
                "]": "RBRACK",
                ":": "COLON",
                ";": "SEMI",
                ",": "COMMA",
            }
            tokens.append(Token(kinds[ch], ch, line, start_col))
            i += 1
            col += 1
            continue
        if ch == "@":
            i += 1
            col += 1
            buf: list[str] = []
            while i < n and (source[i].isalnum() or source[i] in "._(),"):
                buf.append(source[i])
                i += 1
                col += 1
            if not buf:
                raise ParseError(f"{filename}:{line}:{start_col}: expected section id after '@'")
            tokens.append(Token("SECTION", "".join(buf), line, start_col))
            continue
        if ch == '"':
            i += 1
            col += 1
            buf = []
            while i < n and source[i] != '"':
                if source[i] == "\\" and i + 1 < n:
                    nxt = source[i + 1]
                    if nxt in ('"', "\\"):
                        buf.append(nxt)
                        i += 2
                        col += 2
                        continue
                if source[i] == "\n":
                    raise ParseError(f"{filename}:{line}:{start_col}: unterminated string literal")
                buf.append(source[i])
                i += 1
                col += 1
            if i >= n:
                raise ParseError(f"{filename}:{line}:{start_col}: unterminated string literal")
            i += 1
            col += 1
            tokens.append(Token("STRING", "".join(buf), line, start_col))
            continue
        if ch.isdigit():
            buf = []
            while i < n and source[i].isdigit():
                buf.append(source[i])
                i += 1
                col += 1
            tokens.append(Token("INT", "".join(buf), line, start_col))
            continue
        if ch.isalpha() or ch == "_":
            buf = []
            while i < n and (source[i].isalnum() or source[i] in "_.-"):
                buf.append(source[i])
                i += 1
                col += 1
            tokens.append(Token("IDENT", "".join(buf), line, start_col))
            continue
        raise ParseError(f"{filename}:{line}:{start_col}: unexpected character {ch!r}")

    tokens.append(Token("EOF", "", line, col))
    return tokens


class _Parser:
    def __init__(self, tokens: list[Token], filename: str) -> None:
        self._tokens = tokens
        self._pos = 0
        self._filename = filename

    def _peek(self) -> Token:
        return self._tokens[self._pos]

    def _advance(self) -> Token:
        tok = self._tokens[self._pos]
        self._pos += 1
        return tok

    def _expect(self, kind: str, value: str | None = None) -> Token:
        tok = self._peek()
        if tok.kind != kind or (value is not None and tok.value != value):
            want = f"{kind}({value!r})" if value is not None else kind
            raise ParseError(
                f"{self._filename}:{tok.line}:{tok.column}: "
                f"expected {want}, found {tok.kind}({tok.value!r})"
            )
        return self._advance()

    def parse_program(self) -> Program:
        self._expect("IDENT", "license")
        title = self._expect("STRING").value
        self._expect("IDENT", "edition")
        edition = self._expect("IDENT").value
        self._expect("LBRACE")
        clauses: list[ClauseDecl] = []
        while self._peek().kind != "RBRACE":
            clauses.append(self._parse_clause())
        self._expect("RBRACE")
        self._expect("EOF")
        return Program(title=title, edition=edition, clauses=tuple(clauses))

    def _parse_clause(self) -> ClauseDecl:
        kind_tok = self._expect("IDENT")
        try:
            kind = ClauseKind(kind_tok.value)
        except ValueError as exc:
            raise ParseError(
                f"{self._filename}:{kind_tok.line}:{kind_tok.column}: "
                f"unknown clause kind {kind_tok.value!r}"
            ) from exc
        name = self._expect("IDENT").value
        section = self._expect("SECTION").value
        self._expect("LBRACE")
        fields: dict[str, FieldValue] = {}
        while self._peek().kind != "RBRACE":
            key_tok = self._expect("IDENT")
            if key_tok.value in fields:
                raise ParseError(
                    f"{self._filename}:{key_tok.line}:{key_tok.column}: "
                    f"duplicate field {key_tok.value!r}"
                )
            self._expect("COLON")
            val = self._parse_value()
            self._expect("SEMI")
            fields[key_tok.value] = val
        self._expect("RBRACE")
        return ClauseDecl(
            kind=kind,
            name=name,
            section=section,
            fields=fields,
            span=SourceSpan(self._filename, kind_tok.line, kind_tok.column),
        )

    def _parse_value(self) -> FieldValue:
        tok = self._peek()
        if tok.kind == "STRING":
            return self._advance().value
        if tok.kind == "INT":
            return int(self._advance().value)
        if tok.kind == "IDENT":
            raw = self._advance().value
            if raw == "true":
                return True
            if raw == "false":
                return False
            return raw
        if tok.kind == "LBRACK":
            self._advance()
            items: list[str] = []
            while self._peek().kind != "RBRACK":
                elem = self._peek()
                if elem.kind in ("IDENT", "STRING"):
                    items.append(self._advance().value)
                else:
                    raise ParseError(
                        f"{self._filename}:{elem.line}:{elem.column}: "
                        f"expected list item, got {elem.kind}"
                    )
                if self._peek().kind == "COMMA":
                    self._advance()
            self._expect("RBRACK")
            return tuple(items)
        raise ParseError(
            f"{self._filename}:{tok.line}:{tok.column}: "
            f"expected value, got {tok.kind}({tok.value!r})"
        )


def parse_source(source: str, filename: str = "<input>") -> Program:
    return _Parser(tokenize(source, filename=filename), filename=filename).parse_program()


def parse_file(path: Path) -> Program:
    return parse_source(path.read_text(encoding="utf8"), filename=str(path))


def _format_value(val: FieldValue) -> str:
    if isinstance(val, bool):
        return "true" if val else "false"
    if isinstance(val, int):
        return str(val)
    if isinstance(val, tuple):
        return "[" + ", ".join(val) + "]"
    if all(ch.isalnum() or ch in "_-" for ch in val) and val not in ("true", "false"):
        return val
    escaped = val.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def pretty_print(program: Program) -> str:
    """Format a Program AST back into canonical .flaw source."""
    lines: list[str] = [f'license "{program.title}" edition {program.edition} {{', ""]
    for decl in program.clauses:
        lines.append(f"  {decl.kind.value} {decl.name} @{decl.section} {{")
        for key, val in decl.fields.items():
            lines.append(f"    {key}: {_format_value(val)};")
        lines.append("  }")
        lines.append("")
    lines.append("}")
    return "\n".join(lines) + "\n"
