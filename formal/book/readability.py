"""Automated plain-text readability linter for next-edition license drafts."""

import re
from dataclasses import dataclass

from formal.book.editions import CompiledEdition
from formal.book.grammar import Role

MAX_LINE_WIDTH = 80
MAX_SENTENCE_WORDS = 65
MAX_CONDITIONAL_DEPTH = 4
CONDITIONAL_RE = re.compile(r"\b(if|unless|provided|except|whether|where)\b", re.IGNORECASE)


@dataclass(frozen=True)
class Finding:
    code: str
    unit: str
    message: str


@dataclass(frozen=True)
class ReadabilityReport:
    ok: bool
    max_line_width: int
    max_sentence_words: int
    max_conditional_depth: int
    findings: tuple[Finding, ...]


def check_readability(
    compiled: CompiledEdition,
    *,
    max_line_width: int = MAX_LINE_WIDTH,
    max_sentence_words: int = MAX_SENTENCE_WORDS,
    max_conditional_depth: int = MAX_CONDITIONAL_DEPTH,
) -> ReadabilityReport:
    """Audit line width, trailing spaces, sentence complexity, guide parity, and signposts."""
    findings: list[Finding] = []
    observed_line_width = 0
    observed_sentence_words = 0
    observed_cond_depth = 0

    guide_chunks: list[str] = []
    sec1_text = ""

    line_owner: dict[int, str] = {}
    for span in compiled.spans:
        for ln_no in range(span.start_line, span.end_line + 1):
            line_owner.setdefault(ln_no, span.key)

    for ln_no, line in enumerate(compiled.text.splitlines(), 1):
        owner = line_owner.get(ln_no, f"L{ln_no}")
        width = len(line)
        if width > observed_line_width:
            observed_line_width = width
        if width > max_line_width:
            findings.append(
                Finding(
                    "LINE_WIDTH",
                    owner,
                    f"line {ln_no} width {width} exceeds {max_line_width}: {line[:60]!r}",
                )
            )
        if line != line.rstrip(" "):
            findings.append(
                Finding(
                    "TRAILING_WHITESPACE",
                    owner,
                    f"trailing whitespace on line {ln_no} ({width} cols)",
                )
            )

    for node, span in zip(compiled.book, compiled.spans, strict=True):
        if node.role == Role.GUIDE:
            guide_chunks.append(span.text)
        if node.key == "1":
            sec1_text = span.text

        if node.role in (Role.TERM, Role.DEFINITION):
            flat = " ".join(span.text.split())
            for sent in re.split(r"(?<=[.!?])\s+", flat):
                words = len(sent.split())
                if words > observed_sentence_words:
                    observed_sentence_words = words
                if words > max_sentence_words:
                    findings.append(
                        Finding(
                            "LONG_SENTENCE",
                            node.key,
                            f"sentence has {words} words (limit {max_sentence_words}): "
                            f"{sent[:70]!r}...",
                        )
                    )
                depth = len(CONDITIONAL_RE.findall(sent))
                if depth > observed_cond_depth:
                    observed_cond_depth = depth
                if depth > max_conditional_depth:
                    findings.append(
                        Finding(
                            "CONDITIONAL_DEPTH",
                            node.key,
                            f"sentence has {depth} conditional markers "
                            f"(limit {max_conditional_depth}): {sent[:70]!r}...",
                        )
                    )

    guide_text = " ".join(" ".join(guide_chunks).split()).lower()
    if "fork that upstream repository." in guide_text:
        findings.append(
            Finding(
                "GUIDE_ROUTE_PARITY",
                "guide.fork",
                "built-in guide commands forking instead of presenting all §11.3(c) routes equally",
            )
        )
    for required_route in ("pull request", "public fork", "patch"):
        if required_route not in guide_text:
            findings.append(
                Finding(
                    "GUIDE_ROUTE_PARITY",
                    "guide.routes",
                    f"built-in guide omits allowed §11.3(c) route {required_route!r}",
                )
            )
    if "no usable" not in guide_text and "another public" not in guide_text:
        findings.append(
            Finding(
                "GUIDE_ROUTE_PARITY",
                "guide.routes",
                "built-in guide omits the §11.3(c) fallback when no official location is usable",
            )
        )

    if "11.1" not in sec1_text:
        findings.append(
            Finding(
                "GLOSSARY_SIGNPOST",
                "1",
                "Section 1 heading does not signpost additional definitions in Section 11.1",
            )
        )

    return ReadabilityReport(
        ok=not findings,
        max_line_width=observed_line_width,
        max_sentence_words=observed_sentence_words,
        max_conditional_depth=observed_cond_depth,
        findings=tuple(findings),
    )


def render_readability_markdown(
    rc3_report: ReadabilityReport, draft_report: ReadabilityReport, edition_id: str
) -> str:
    """Render a concise readability comparison table between frozen RC3 and a candidate edition."""
    lines = [
        f"# Plain-text readability report: `rc3` vs `{edition_id}`",
        "",
        "| Metric | Frozen `rc3` | Candidate `" + edition_id + "` | Target |",
        "| --- | ---: | ---: | --- |",
        f"| Max line width (cols) | {rc3_report.max_line_width} "
        f"| {draft_report.max_line_width} | ≤ {MAX_LINE_WIDTH} |",
        f"| Longest operative sentence (words) | {rc3_report.max_sentence_words} "
        f"| {draft_report.max_sentence_words} | ≤ {MAX_SENTENCE_WORDS} |",
        f"| Max conditional markers / sentence | {rc3_report.max_conditional_depth} "
        f"| {draft_report.max_conditional_depth} | ≤ {MAX_CONDITIONAL_DEPTH} |",
        f"| Total lint findings | {len(rc3_report.findings)} "
        f"| {len(draft_report.findings)} | 0 |",
        "",
        f"Status for `{edition_id}`: **{'PASS' if draft_report.ok else 'FAIL'}**.",
        "",
    ]
    if draft_report.findings:
        lines.append("## Findings")
        lines.append("")
        for f in draft_report.findings:
            lines.append(f"- `{f.code}` (`{f.unit}`): {f.message}")
        lines.append("")
    return "\n".join(lines)
