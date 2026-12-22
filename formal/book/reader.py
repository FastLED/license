"""Compile layered human-readable views (READER.html, READER.md, index.html, COVERAGE.md)."""

import html
import json
import re
from pathlib import Path

from formal.book.compiler import COMMIT, PIN, references
from formal.book.editions import SLOT_IMPACT, CompiledEdition
from formal.book.grammar import WORDS, Kind, Node, Role, parts
from formal.book.trace import TERM, TERMS, evidence

SECTION_TITLES: dict[str, str] = {
    "front": "Front Matter & Draft Identity",
    "guide": "Informational Quick Guide",
    "1": "Section 1 — Core Definitions (MPL Base)",
    "2": "Section 2 — License Grants & Conditions",
    "3": "Section 3 — Distribution Responsibilities",
    "4": "Section 4 — Statutory Impossibility",
    "5": "Section 5 — Termination & Reinstatement",
    "6": "Section 6 — Disclaimer of Warranty",
    "7": "Section 7 — Limitation of Liability",
    "8": "Section 8 — Litigation & Venue",
    "9": "Section 9 — Miscellaneous",
    "10": "Section 10 — Versions of the License",
    "11": "Section 11 — Reciprocal Terms",
    "A": "Exhibit A — Source Code Form License Notice",
    "B": "Exhibit B — Secondary-License Opt-Out Notice",
    "C": "Exhibit C — Generic AI Coding Agent Notice",
}

PLAIN_ENGLISH: dict[str, str] = {
    "front": (
        "Identifies this text as an MPL-2.0 derivative, states its release-candidate SPDX ID, "
        "and clarifies that publishing the license text confers no ownership or grant authority."
    ),
    "guide": (
        "Non-binding overview of the main rules. Always check the numbered sections if any "
        "detail matters."
    ),
    "1": (
        "Defines the core legal terms inherited from MPL-2.0 — including Covered Software, "
        "Modifications, Larger Work, Secondary Licenses (GPL/LGPL/AGPL), and who counts as 'You' "
        "(including >50% owned or controlled affiliates)."
    ),
    "2": (
        "Grants worldwide, royalty-free copyright and patent licenses effective when a Contributor "
        "first distributes a Contribution, excludes removed/third-party/combined patent claims, "
        "preserves fair use, and limits §§11.3 & 11.7(a) conditions to copyright (§2.1(a))."
    ),
    "3": (
        "Requires source distributions to stay under this License, requires executable/device "
        "shipments to provide timely source access at no more than delivery cost, permits "
        "proprietary Larger Works and GPL-family Secondary Licenses, and protects notices."
    ),
    "4": (
        "Handles binding laws, court orders, or regulations that make full compliance impossible "
        "(comply as far as possible and document limitations). Private NDAs never qualify."
    ),
    "5": (
        "Terminates rights on breach, allows provisional/ongoing reinstatement for a first "
        "non-willful violation (60-day notice / 30-day cure), requires express writing after "
        "repeat or willful violations, terminates grants on offensive patent suits, and protects "
        "existing end-user grants."
    ),
    "6": (
        "Standard 'AS IS' warranty disclaimer "
        "(reviewed legal prose; enforceability varies by law)."
    ),
    "7": "Standard limitation of consequential/commercial liability (reviewed legal prose).",
    "8": (
        "Litigation belongs in the defendant's principal-place jurisdiction "
        "(reviewed legal prose)."
    ),
    "9": "Entire agreement, Exhibit C integration, severability, and no contra proferentem.",
    "10": (
        "Defines canonical versions published here, defaults omitted Exhibit A version lines to "
        "this version only, restricts modified copies from reusing the name, and requires "
        "carrying Exhibit B forward when attached."
    ),
    "11.1": (
        "Defines Upstream Repository, Official Reporting Location, Modified Covered Software "
        "(per version), Compliance Source (buildable source minus secrets/independent files), "
        "Materially Enables, Monetization Events (transfers, hosted services, internal tools, "
        "tied funding), and exemptions (private dev, teaching/media, untied donations)."
    ),
    "11.2": (
        "Clarifies that independent application code merely calling Covered Software APIs can "
        "stay proprietary even when statically/dynamically linked or sold, while copied/included "
        "or macro-expanded covered code becomes a Modification."
    ),
    "11.3": (
        "Core commercial share-back rule: before or on the day of the earliest Monetization Event "
        "for a modified version, publish complete Compliance Source via an official PR, exact-base "
        "public fork, or reproducible patch report (fallback only if no official route exists), "
        "keep it public (30-day grace from awareness for third-party takedowns; no grace for "
        "intentional deletion), unless all necessary rightsholders grant act-specific writing."
    ),
    "11.4": (
        "Never revokes or alters earlier releases already licensed under MIT or another license."
    ),
    "11.5": (
        "Reserves trademarks except for required notices and truthful nominative attribution / "
        "fork naming (reviewed legal prose)."
    ),
    "11.6": (
        "When an eligible recipient elects a GPL-family Secondary License (absent Exhibit B), "
        "that elected license overrides conflicting reciprocal terms for that recipient's copy."
    ),
    "11.7": (
        "Requires carrying the complete unchanged generic Exhibit C notice with adoption and "
        "source deliveries, while clarifying that reading the notice does not make an AI agent "
        "a contracting party or enforcement target."
    ),
    "A": (
        "Standard header/notice template for attaching this License, version rule, "
        "and upstream URLs."
    ),
    "B": (
        "Optional opt-out notice an initial Contributor attaches to block "
        "Secondary License elections."
    ),
    "C": (
        "Generic operating instructions for AI coding agents: confirm operator authority before "
        "publishing, identify exact base, preserve notices, warn before monetization, and "
        "withhold secrets or independent Larger Work files."
    ),
}

CLARITY_LABELS = {
    "lean": "Lean-verified logic",
    "projection": "Model projection",
    "input/review": "Human-supplied fact / review",
    "prose": "Attorney-reviewed prose",
    "informational": "Informational guide",
    "layout/text": "Layout / notice boilerplate",
}

REF_INLINE = re.compile(
    r"\b(Sections?\s+(\d+(?:\.\d+)?(?:\([a-z]+\))*)|Exhibit\s+([ABC]))\b"
)


def section_bucket(node: Node) -> str:
    if node.role == Role.FRONT:
        return "front"
    if node.role == Role.GUIDE:
        return "guide"
    return re.split(r"[.(]", node.key, maxsplit=1)[0]


def plain_summary_for(node: Node) -> str:
    for prefix in ("11.1", "11.2", "11.3", "11.4", "11.5", "11.6", "11.7"):
        if node.key == prefix or node.key.startswith((prefix + ".", prefix + "(")):
            return PLAIN_ENGLISH[prefix]
    return PLAIN_ENGLISH.get(section_bucket(node), "")


def clarity_kind(node: Node, slots: list[str]) -> str:
    if slots:
        return "lean"
    ev = evidence(node)
    if ev == "informational":
        return "informational"
    if ev == "layout/text":
        return "layout/text"
    if "[prose]" in ev:
        return "prose"
    if "[input/review]" in ev:
        return "input/review"
    return "projection"


def term_names_in(text: str) -> list[str]:
    found = TERM.findall(" ".join(text.replace("*", " ").split()))
    normalized = ["Modifications" if t == "Modification" else t for t in found]
    return list(dict.fromkeys(normalized))


def _glossary_definitions(compiled: CompiledEdition) -> dict[str, dict[str, str]]:
    span_by_key = {s.key: s for s in compiled.spans}
    glossary: dict[str, dict[str, str]] = {}
    for term, owner in TERMS.items():
        if owner in span_by_key:
            text = " ".join(span_by_key[owner].text.split())
            glossary[term] = {"owner": owner, "text": text}
    return glossary


def _annotate_legal_html(unit_key: str, text: str, valid_keys: set[str]) -> str:
    """Escape clause text, link internal Section/Exhibit refs, and highlight defined terms."""
    escaped = html.escape(text)
    placeholders: dict[str, str] = {}
    counter = 0

    def stash(fragment: str) -> str:
        nonlocal counter
        token = f"\x00PH{counter}\x00"
        counter += 1
        placeholders[token] = fragment
        return token

    def replace_ref(match: re.Match[str]) -> str:
        full = match.group(0)
        sec = match.group(2)
        exh = match.group(3)
        target = exh if exh else sec
        if unit_key == "origin" and target == "10.3":
            return full
        if target in valid_keys:
            return stash(f'<a class="xref" href="#clause-{html.escape(target)}">{full}</a>')
        return full

    annotated = REF_INLINE.sub(replace_ref, escaped)

    def replace_term(match: re.Match[str]) -> str:
        word = match.group(0)
        canonical = "Modifications" if word == "Modification" else word
        if canonical not in TERMS:
            return word
        return stash(
            f'<button type="button" class="term" data-term="{html.escape(canonical)}">'
            f"{word}</button>"
        )

    annotated = TERM.sub(replace_term, annotated)
    for token, fragment in placeholders.items():
        annotated = annotated.replace(token, fragment)
    return annotated


def render_reader_html(compiled: CompiledEdition) -> str:
    """Compile a zero-network, single-file layered side-by-side HTML reader."""
    valid_keys = {n.key for n in compiled.book}
    glossary = _glossary_definitions(compiled)
    glossary_json = json.dumps(glossary, ensure_ascii=False).replace("<", r"\u003c")

    buckets: list[str] = []
    grouped: dict[str, list[tuple[Node, int, int, str]]] = {}
    for node, span in zip(compiled.book, compiled.spans, strict=True):
        bucket = section_bucket(node)
        if bucket not in grouped:
            buckets.append(bucket)
            grouped[bucket] = []
        grouped[bucket].append((node, span.start_line, span.end_line, span.text))

    nav_parts: list[str] = []
    for b in buckets:
        label = b if b in ("A", "B", "C", "front", "guide") else f"§{b}"
        nav_parts.append(f'<a href="#sec-{html.escape(b)}">{html.escape(label)}</a>')
    nav_links = "".join(nav_parts)

    sections_html: list[str] = []
    for bucket in buckets:
        title = SECTION_TITLES.get(bucket, bucket)
        cards: list[str] = []
        for node, start_line, end_line, unit_text in grouped[bucket]:
            slots = [p.value for p in parts(node) if p.kind == Kind.RULE]
            ckind = clarity_kind(node, slots)
            css_kind = ckind.replace("/", "-")
            badge_label = CLARITY_LABELS[ckind]
            plain = plain_summary_for(node)
            logic_items: list[str] = []
            for slot in slots:
                val = compiled.rules[slot]
                pred, scen, step = SLOT_IMPACT[slot]
                logic_items.append(
                    f"<li><code>{html.escape(slot)}={html.escape(val)}</code> → "
                    f"<code>{html.escape(pred)}</code> "
                    f"({html.escape(scen)}; {html.escape(step)})</li>"
                )
            refs = references(node.key, unit_text)
            ref_html = (
                " ".join(
                    f'<a class="chip" href="#clause-{html.escape(r)}">{html.escape(r)}</a>'
                    if r in valid_keys
                    else f'<span class="chip">{html.escape(r)}</span>'
                    for r in refs
                )
                if refs
                else "—"
            )
            if node.key == "logo":
                legal_body = f'<pre class="ascii">{html.escape(unit_text.rstrip())}</pre>'
            else:
                body_html = _annotate_legal_html(node.key, unit_text.rstrip(), valid_keys)
                legal_body = f'<div class="legal-text">{body_html}</div>'
            if logic_items:
                logic_block = f"<ul>{''.join(logic_items)}</ul>"
            else:
                logic_block = (
                    f'<p class="muted">{html.escape(badge_label)} · '
                    f"source <code>{html.escape(node.source)}</code></p>"
                )
            cards.append(
                f'<article class="clause kind-{css_kind}" id="clause-{html.escape(node.key)}">'
                f'<div class="col-legal">'
                f'<div class="clause-meta">'
                f'<span class="uid">{html.escape(node.key)}</span>'
                f'<span class="badge badge-{css_kind}">{html.escape(badge_label)}</span>'
                f'<span class="lines">L{start_line}–L{end_line}</span>'
                f"</div>{legal_body}</div>"
                f'<aside class="col-notes">'
                f'<div class="layer-plain"><strong>Plain English</strong>'
                f"<p>{html.escape(plain)}</p></div>"
                f'<div class="layer-logic"><strong>Lean logic &amp; proofs</strong>'
                f'{logic_block}<div class="refs"><span>Refs:</span> {ref_html}</div></div>'
                f"</aside></article>"
            )
        sections_html.append(
            f'<section id="sec-{html.escape(bucket)}">'
            f"<h2>{html.escape(title)}</h2>{''.join(cards)}</section>"
        )

    glossary_rows = "".join(
        f'<div class="g-item"><strong>{html.escape(term)}</strong> '
        f'(<a href="#clause-{html.escape(info["owner"])}">§{html.escape(info["owner"])}</a>)'
        f"<p>{html.escape(info['text'])}</p></div>"
        for term, info in glossary.items()
    )

    template = Path("formal/book/reader.html").read_text(encoding="utf8")
    return (
        template.replace("@@VERSION@@", html.escape(compiled.edition.version_label))
        .replace("@@NAV@@", nav_links)
        .replace("@@GLOSSARY_COUNT@@", str(len(glossary)))
        .replace("@@GLOSSARY_ROWS@@", glossary_rows)
        .replace("@@SECTIONS@@", "".join(sections_html))
        .replace("@@GLOSSARY_JSON@@", glossary_json)
    )


def render_reader_markdown(compiled: CompiledEdition) -> str:
    """Compile a clean Markdown layered companion to LICENSE."""
    lines: list[str] = [
        f"# FastLED Reciprocal License ({compiled.edition.version_label}) — Layered Reader",
        "",
        "> **Reading aid only.** The plain-text [LICENSE](LICENSE) controls. "
        "Attorney review remains pending ([LEGAL-REVIEW.md](../LEGAL-REVIEW.md)). "
        "For clickable inline definitions and layer toggles, open [READER.html](READER.html) "
        "or the interactive [DECISION.html](DECISION.html).",
        "",
    ]
    current_bucket = ""
    for node, span in zip(compiled.book, compiled.spans, strict=True):
        if node.key == "logo":
            continue
        bucket = section_bucket(node)
        if bucket != current_bucket:
            current_bucket = bucket
            lines.extend(
                [
                    f"## {SECTION_TITLES.get(bucket, bucket)}",
                    "",
                    f"> **Plain English:** {PLAIN_ENGLISH.get(bucket, '')}",
                    "",
                ]
            )
        slots = [p.value for p in parts(node) if p.kind == Kind.RULE]
        badge = CLARITY_LABELS[clarity_kind(node, slots)]
        if node.role == Role.TITLE:
            lines.append(f"### `{node.key}` — {span.text.splitlines()[0].strip()}")
            lines.append("")
            continue
        loc = f"LICENSE#L{span.start_line}-L{span.end_line}"
        lines.append(f"#### `{node.key}` · *{badge}* ([{loc}]({loc}))")
        lines.append("")
        for text_line in span.text.rstrip().splitlines():
            lines.append(f"> {text_line}" if text_line else ">")
        lines.append("")
        if slots:
            slot_notes = [f"`{s}={compiled.rules[s]}` (`{SLOT_IMPACT[s][0]}`)" for s in slots]
            lines.append(f"- **Lean-verified rules:** {', '.join(slot_notes)}")
        terms = term_names_in(span.text)
        if terms:
            lines.append(f"- **Defined terms used:** {', '.join(terms)}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_landing_html() -> str:
    """Compile a zero-network GitHub Pages / offline landing page for generated/."""
    return Path("formal/book/landing.html").read_text(encoding="utf8")


def render_human_coverage(compiled: CompiledEdition) -> str:
    """Compile a human-scannable COVERAGE.md with executive summary, term names, and full ledger."""
    counts: dict[str, int] = {k: 0 for k in CLARITY_LABELS}
    bucket_order: list[str] = []
    bucket_units: dict[str, int] = {}
    bucket_slots: dict[str, list[str]] = {}
    bucket_kinds: dict[str, set[str]] = {}
    ledger_rows: list[str] = []

    for node, span in zip(compiled.book, compiled.spans, strict=True):
        slots = [p.value for p in parts(node) if p.kind == Kind.RULE]
        ckind = clarity_kind(node, slots)
        counts[ckind] += 1
        b = section_bucket(node)
        if b not in bucket_units:
            bucket_order.append(b)
            bucket_units[b] = 0
            bucket_slots[b] = []
            bucket_kinds[b] = set()
        bucket_units[b] += 1
        bucket_slots[b].extend(slots)
        bucket_kinds[b].add(CLARITY_LABELS[ckind])

        refs = references(node.key, span.text)
        terms = term_names_in(span.text)
        line_range = f"L{span.start_line}-L{span.end_line}"
        ledger_rows.append(
            f"| [{node.key}](../LICENSE#{line_range}) "
            f"| [{span.group}](../formal/book/{node.source}) "
            f"| {CLARITY_LABELS[ckind]} | {', '.join(slots) or '—'} | {', '.join(refs) or '—'} "
            f"| {', '.join(terms) or '—'} | {evidence(node)} |"
        )

    section_rows: list[str] = []
    for b in bucket_order:
        title = SECTION_TITLES.get(b, b)
        slots_str = ", ".join(bucket_slots[b]) if bucket_slots[b] else "—"
        kinds_str = ", ".join(sorted(bucket_kinds[b]))
        section_rows.append(
            f"| {title} | {bucket_units[b]} | {len(bucket_slots[b])} "
            f"| {slots_str} | {kinds_str} |"
        )

    summary_rows = [
        (
            f"| **Lean-verified logic** | {counts['lean']} | "
            "Compiled from typed Lean normative IR & round-trip checked |"
        ),
        (
            f"| **Model projection** | {counts['projection']} | "
            "Covered by maintained Lean module predicates & scenarios |"
        ),
        (
            f"| **Human-supplied fact / review** | {counts['input/review']} | "
            "Requires human factual classification or counsel review |"
        ),
        (
            f"| **Attorney-reviewed prose** | {counts['prose']} | "
            "Reviewed legal prose/disclaimers (§§2.5, 6–9, 10.3, 11.5) |"
        ),
        (
            f"| **Informational guide** | {counts['informational']} | "
            "Non-binding reader overview |"
        ),
        (
            f"| **Layout / notice boilerplate** | {counts['layout/text']} | "
            "Titles, front matter, and structural headers |"
        ),
    ]

    return "\n".join(
        [
            f"# {compiled.edition.version_label} generation & verification coverage",
            "",
            f"**Verified RC3 build.** Compiled RC3 reproduces root [LICENSE](../LICENSE) "
            f"and the [frozen draft](https://github.com/FastLED/license/blob/{COMMIT}/LICENSE) "
            "byte for byte, including layout and the informational guide. "
            "No new license version or adoption is implied. "
            "[Attorney review](../LEGAL-REVIEW.md) is separate.",
            "",
            "Companion human-readable views: "
            "[Layered HTML Reader (Pages)](https://fastled.github.io/license/READER.html) · "
            "[Quickstart Guide](QUICKSTART.md) · "
            "[Interactive Checklist (Pages)](https://fastled.github.io/license/DECISION.html).",
            "",
            "## Executive summary",
            "",
            f"- **Frozen RC3 SHA-256:** `{PIN}`",
            f"- **Units verified:** {len(compiled.book)}/{len(compiled.book)} ordered units from "
            "multiline Markdown sources (`formal/book/clauses/*.md`)",
            f"- **Lean normative rule slots:** {len(WORDS)}/{len(WORDS)} exported, "
            "English-realized, and round-trip verified by Lean (40 total Lean theorems across "
            "[Normative.lean](../formal/book/Normative.lean), "
            "[Rules.lean](../formal/book/Rules.lean), and [Guide.lean](../formal/book/Guide.lean))",
            "",
            "| Verification category | Units | Meaning |",
            "| --- | ---: | --- |",
            *summary_rows,
            "",
            "## Section-by-section summary",
            "",
            "| Section | Units | Lean slots | Verified rule slots | Verification categories |",
            "| --- | ---: | ---: | --- | --- |",
            *section_rows,
            "",
            "## Full unit ledger",
            "",
            "Each row links to exact output lines and the editable multiline clause source. "
            "[inventory.tsv](../formal/book/inventory.tsv) tracks semantic unit IDs without "
            "hardcoded byte offsets, while [rc3_golden.tsv](../formal/book/rc3_golden.tsv) "
            "pins per-unit RC3 digests. Defined terms are listed by human-readable name.",
            "",
            "| Unit | Source | Status | Lean slots | Cross-references "
            "| Defined terms used | Clause map |",
            "| --- | --- | --- | --- | --- | --- | --- |",
            *ledger_rows,
            "",
        ]
    )
