"""Deterministically compile the Attorney Review Packet (generated/REVIEW-PACKET.md)."""

import difflib
import re
from pathlib import Path

from formal.book.compiler import PIN
from formal.book.editions import SLOT_IMPACT, CompiledEdition
from formal.book.grammar import Kind, parts
from formal.book.reader import PLAIN_ENGLISH, SECTION_TITLES, clarity_kind, section_bucket

MPL_SECTION_HEADINGS: list[tuple[str, str]] = [
    ("1", "1. Definitions"),
    ("2", "2. License Grants and Conditions"),
    ("3", "3. Responsibilities"),
    ("4", "4. Inability to Comply Due to Statute or Regulation"),
    ("5", "5. Termination"),
    ("6", "*  6. Disclaimer of Warranty"),
    ("7", "*  7. Limitation of Liability"),
    ("8", "8. Litigation"),
    ("9", "9. Miscellaneous"),
    ("10", "10. Versions of the License"),
    ("A", "Exhibit A - Source Code Form License Notice"),
    ("B", 'Exhibit B - "Incompatible With Secondary Licenses" Notice'),
]

SECTION_MATTERS: dict[str, tuple[str, ...]] = {
    "1": ("PR-0002", "PR-0008", "PR-0009"),
    "2": ("PR-0005", "PR-0006", "PR-0007", "PR-0008"),
    "3": ("PR-0002", "PR-0009", "PR-0010", "PR-0018"),
    "4": ("PR-0015",),
    "5": ("PR-0011", "PR-0012", "PR-0013", "PR-0015"),
    "6": ("PR-0015",),
    "7": ("PR-0013", "PR-0015"),
    "8": ("PR-0017", "PR-0020"),
    "9": ("PR-0005", "PR-0015"),
    "10": ("PR-0002", "PR-0008"),
    "11": ("PR-0001", "PR-0006", "PR-0007", "PR-0010", "PR-0016", "PR-0018"),
    "A": ("PR-0005", "PR-0016"),
    "B": ("PR-0002",),
    "C": ("PR-0005", "PR-0006"),
}

MATTER_LINKS: dict[str, str] = {
    "PR-0001": "../docs/research/matters/remedies/agpl-noncompliance-judicial-remedies.md",
    "PR-0002": (
        "../docs/research/matters/license-comparison/"
        "copyleft-source-availability-license-landscape.md"
    ),
    "PR-0005": "../docs/research/matters/doctrine/public-license-formation-and-assent.md",
    "PR-0006": (
        "../docs/research/matters/doctrine/"
        "copyright-condition-versus-contract-covenant.md"
    ),
    "PR-0007": "../docs/research/matters/doctrine/copyright-preemption-and-nexus.md",
    "PR-0008": (
        "../docs/research/matters/doctrine/"
        "ownership-standing-and-third-party-beneficiaries.md"
    ),
    "PR-0009": (
        "../docs/research/matters/scope/"
        "covered-work-derivative-linking-and-source-scope.md"
    ),
    "PR-0010": (
        "../docs/research/matters/scope/"
        "distribution-network-use-and-deployment-triggers.md"
    ),
    "PR-0011": (
        "../docs/research/matters/remedies/"
        "termination-notice-cure-reinstatement-and-past-liability.md"
    ),
    "PR-0012": (
        "../docs/research/matters/remedies/"
        "injunction-specific-performance-impoundment-and-contempt.md"
    ),
    "PR-0013": (
        "../docs/research/matters/remedies/"
        "damages-profits-fees-and-commercial-license-valuation.md"
    ),
    "PR-0015": (
        "../docs/research/matters/defenses/"
        "open-source-enforcement-defenses-and-remedial-limits.md"
    ),
    "PR-0016": (
        "../docs/research/matters/evidence/"
        "evidence-preservation-version-attribution-and-source-availability.md"
    ),
    "PR-0017": (
        "../docs/research/matters/procedure/"
        "pleading-jurisdiction-venue-choice-of-law-and-discovery.md"
    ),
    "PR-0018": (
        "../docs/research/matters/supply-chain/"
        "downstream-recipients-manufacturers-resellers-and-secondary-liability.md"
    ),
    "PR-0020": (
        "../docs/research/matters/procedure/"
        "comparative-and-cross-border-enforcement.md"
    ),
}

OPEN_COUNSEL_TENSIONS: tuple[tuple[str, str, str, str], ...] = (
    (
        "§2.7 vs. §5.1",
        "Copyright-only condition vs. indirect patent termination",
        "AI-AUDIT.md, COVERAGE.md (Q22), LEGAL-REVIEW.md #3, RC4.trackStatus",
        "RC3 leaves §5.1's 'any of its terms' open to indirect patent termination; "
        "rc4-draft aligns §5.1 explicitly with §2.7 (proved in "
        "RC4.patentUnaffectedByReciprocityBreach). "
        "Confirm preferred allocation with counsel.",
    ),
    (
        "§5.1(a,b) (#30)",
        "Late-cure Day 52/60 status & repeat/willful reinstatement harshness",
        "AI-AUDIT.md (Case G), Remedies.lean (RC3 & RC4), #30",
        "rc4-draft replaces RC3's vacuous already-compliant sentence and undefined willful cliff "
        "with an MPL-2.0/GPLv3-aligned cure model (proved in RC4.noSilentLimbo & "
        "RC4.lateCureExplicitFinalTermination). Confirm with counsel before promotion.",
    ),
    (
        "§11.1 & §11.3 (#31)",
        "Copyright nexus, 50/50 JV control, hollow-shell shims & dark-URL forks",
        "LEGAL-REVIEW.md #5–#6, #31, formal/lang/rc4.flaw",
        "rc4-draft closes 50/50 JV control (>=50% in rc4.flaw), hollow-shell proprietary shims "
        "(§11.1.source), and unlisted forks (§11.1.public/§11.3(c)(ii)). Confirm copyright nexus, "
        "contract fallback, preemption, exhaustion, and retired-tool causation with counsel.",
    ),
    (
        "§11.3(d,e)",
        "Surviving-copy specificity & third-party interference window",
        "AI-AUDIT.md (Cases C–D), History.lean",
        "Confirm what counts as a qualifying surviving copy after partial merge or host removal, "
        "and confirm proof burdens for outside-control awareness.",
    ),
    (
        "§11.3(c) & RC4 (#38)",
        "Upstream-first routes vs. proposed durable upstream receipts",
        "#38, formal/experiments/rc4_receipt/disclosure.md",
        "RC3 and rc4-draft retain discoverable public forks without requiring an upstream "
        "receipt. Offline Lean/Z3/dual-custodian evaluation (#38) recommends HOLD / NO-GO on "
        "making third-party receipts mandatory until neutral archive custody, clock authority, "
        "and sunset rules are solved.",
    ),
    (
        "§§2.3, 11.5",
        "Trademark reservations vs. nominative attribution and fork naming",
        "AI-AUDIT.md, COVERAGE.md",
        "Verify alignment between §2.3's narrow §3.4 trademark carve-out and §11.5(b)'s "
        "nominative upstream attribution and customary fork-naming allowances.",
    ),
    (
        "§11.6 & Exhibit B",
        "Default GPL-family Secondary License compatibility & service-only scope",
        "LEGAL-REVIEW.md #4, Reciprocity.lean",
        "Confirm version-specific GPL/LGPL/AGPL conflict priority, notice preservation bounds, "
        "and whether a recipient service-only election displaces §11.3.",
    ),
    (
        "§11.7 & Exhibit C",
        "Mandatory AI-notice inclusion condition vs. non-party agent guidance",
        "LEGAL-REVIEW.md #7, Notice.lean",
        "Confirm that requiring inclusion as a copyright condition (§2.7/§11.7(a)) remains "
        "legally separable from Exhibit C's non-binding operating instructions to agents.",
    ),
    (
        "Exhibit A",
        "'Should identify' official locations vs. limits on omission",
        "AI-AUDIT.md, COVERAGE.md",
        "Confirm interaction between 'should identify' in Exhibit A and the sentence permitting "
        "omission only when the project has no usable public repository or reporting mechanism.",
    ),
    (
        "Section 8 & Strategy",
        "Defendant-principal-place venue, sunset/reversion, and MPL-2.0 baseline option",
        "LEGAL-REVIEW.md Open Items, #31",
        "Decide whether to keep MPL-2.0 Section 8 venue, whether to add a BUSL/FSL-style sunset, "
        "and whether unmodified MPL-2.0 + separate permissions better fits adopter goals.",
    ),
)


def _split_mpl_sections(mpl_text: str) -> dict[str, str]:
    lines = mpl_text.splitlines()
    starts: list[tuple[str, int]] = []
    for sec_id, marker in MPL_SECTION_HEADINGS:
        idx = next((i for i, ln in enumerate(lines) if ln.startswith(marker)), None)
        if idx is not None:
            # For framed §§6–7, back up to the top border line (****...).
            if sec_id in ("6", "7") and idx >= 2 and lines[idx - 2].startswith("****"):
                idx -= 2
            starts.append((sec_id, idx))
    sections: dict[str, str] = {}
    for pos, (sec_id, start_idx) in enumerate(starts):
        end_idx = starts[pos + 1][1] if pos + 1 < len(starts) else len(lines)
        sections[sec_id] = "\n".join(lines[start_idx:end_idx]).strip() + "\n"
    return sections


def _group_edition_sections(compiled: CompiledEdition) -> dict[str, str]:
    buckets: dict[str, list[str]] = {}
    for node, span in zip(compiled.book, compiled.spans, strict=True):
        b = section_bucket(node)
        buckets.setdefault(b, []).append(span.text)
    return {b: "".join(parts_list).strip() + "\n" for b, parts_list in buckets.items()}


def _section_diff_stats(old_text: str, new_text: str) -> tuple[int, int, str]:
    diff_lines = list(
        difflib.unified_diff(
            old_text.splitlines(keepends=True),
            new_text.splitlines(keepends=True),
            fromfile="MPL-2.0.txt",
            tofile="RC3",
            n=1,
        )
    )
    added = sum(1 for ln in diff_lines if ln.startswith("+") and not ln.startswith("+++"))
    removed = sum(1 for ln in diff_lines if ln.startswith("-") and not ln.startswith("---"))
    return added, removed, "".join(diff_lines).rstrip()


def render_review_packet(
    rc3: CompiledEdition,
    rc4: CompiledEdition,
    mpl_path: Path = Path("MPL-2.0.txt"),
) -> str:
    """Compile a counsel-ready review dossier with MPL-2.0 redlines, proofs, and open items."""
    mpl_sections = _split_mpl_sections(mpl_path.read_text(encoding="utf8"))
    rc3_sections = _group_edition_sections(rc3)
    rc4_sections = _group_edition_sections(rc4)

    lines: list[str] = [
        "# FastLED Reciprocal License — Attorney Review Packet",
        "",
        "> **STATUS: PENDING ATTORNEY REVIEW.** This compiled packet is an engineering and "
        "paralegal navigation aid. It **does not constitute legal advice or attorney approval**, "
        "does not modify [LEGAL-REVIEW.md](../LEGAL-REVIEW.md), and does not authorize promotion "
        "([#61](https://github.com/FastLED/license/issues/61)) or final identifier stamping "
        "([#44](https://github.com/FastLED/license/issues/44)).",
        "",
        f"- **Frozen RC3 candidate:** [LICENSE](../LICENSE) (SHA-256 `{PIN}`)",
        "- **Next-edition readability candidate:** "
        "[generated/rc4-draft/LICENSE](rc4-draft/LICENSE) "
        "([diff from RC3](rc4-draft/DIFF-FROM-RC3.md) · "
        "[readability metrics](rc4-draft/READABILITY.md))",
        "- **Interactive & layered aids:** "
        "[Layered Reader (Pages)](https://fastled.github.io/license/READER.html) · "
        "[Quickstart](QUICKSTART.md) · "
        "[Interactive Checklist (Pages)](https://fastled.github.io/license/DECISION.html) · "
        "[Adversarial AI Audit Protocol](../formal/book/AI-AUDIT.md)",
        "",
        "## 1. Section-aligned redline from MPL-2.0",
        "",
        "Comparison between unmodified [MPL-2.0.txt](../MPL-2.0.txt) (under MPL §10.3), frozen "
        "`rc3`, and readability-polished `rc4-draft`.",
        "",
        "| Section | MPL-2.0 → RC3 | RC3 → `rc4-draft` | Status |",
        "| --- | --- | --- | --- |",
    ]

    ordered_sections = [
        "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "A", "B", "C"
    ]
    redline_blocks: list[str] = []
    for sec in ordered_sections:
        title = SECTION_TITLES[sec]
        rc3_txt = rc3_sections.get(sec, "")
        rc4_txt = rc4_sections.get(sec, "")
        rc4_changed = rc3_txt != rc4_txt
        rc4_note = (
            "readability/identity edits (0 Lean rule changes)" if rc4_changed else "identical"
        )
        if sec not in mpl_sections:
            lines.append(f"| {title} | **New addition** (not in MPL-2.0) | {rc4_note} | New |")
            continue
        added, removed, udiff = _section_diff_stats(mpl_sections[sec], rc3_txt)
        if added == 0 and removed == 0:
            lines.append(f"| {title} | Unchanged from MPL-2.0 | {rc4_note} | Verbatim |")
        else:
            lines.append(f"| {title} | `+{added} / -{removed}` lines | {rc4_note} | Modified |")
            redline_blocks.extend(
                [
                    f"<details><summary>{title} (MPL-2.0 → RC3: +{added}/-{removed})</summary>",
                    "",
                    "```diff",
                    udiff,
                    "```",
                    "",
                    "</details>",
                    "",
                ]
            )

    lines.extend(["", "### Detailed MPL-2.0 → RC3 section diffs", "", *redline_blocks])

    lines.extend(
        [
            "## 2. Clause-by-clause review dossier",
            "",
            "| Section | Plain-English intent | Lean normative slots & theorems | "
            "Paralegal research matters |",
            "| --- | --- | --- | --- |",
        ]
    )

    slots_by_sec: dict[str, list[str]] = {sec: [] for sec in ordered_sections}
    for node in rc3.book:
        b = section_bucket(node)
        if b in slots_by_sec:
            slots_by_sec[b].extend(p.value for p in parts(node) if p.kind == Kind.RULE)

    for sec in ordered_sections:
        title = SECTION_TITLES[sec]
        intent = (
            PLAIN_ENGLISH.get(sec)
            or "Reciprocal definitions, boundaries, commercial share-back, earlier-release "
            "protections, trademarks, Secondary Licenses, and AI Coding Agent Notice."
        )
        slots = slots_by_sec[sec]
        if slots:
            theorems = list(dict.fromkeys(SLOT_IMPACT[s][0] for s in slots))
            lean_col = f"{len(slots)} slots: " + ", ".join(f"`{t}`" for t in theorems)
        else:
            has_prose = any(
                clarity_kind(n, []) == "prose" for n in rc3.book if section_bucket(n) == sec
            )
            lean_col = "Attorney-reviewed prose" if has_prose else "Model projection / notice"
        matters = [
            f"[{m}]({MATTER_LINKS[m]})" for m in SECTION_MATTERS.get(sec, ()) if m in MATTER_LINKS
        ]
        matters_col = ", ".join(matters) or "—"
        lines.append(f"| {title} | {intent} | {lean_col} | {matters_col} |")

    lines.extend(
        [
            "",
            "## 3. Open counsel decision ledger",
            "",
            "Consolidated from [AI-AUDIT.md](../formal/book/AI-AUDIT.md), "
            "[LEGAL-REVIEW.md](../LEGAL-REVIEW.md), [COVERAGE.md](COVERAGE.md), "
            "and open tracking issues (`#30`, `#31`, `#38`).",
            "",
            "| Provision | Tension / Decision | Source | Question for counsel |",
            "| --- | --- | --- | --- |",
        ]
    )
    for prov, topic, src, question in OPEN_COUNSEL_TENSIONS:
        lines.append(f"| **{prov}** | {topic} | {src} | {question} |")

    lines.extend(
        [
            "",
            "## 4. Continuous adversarial AI review status",
            "",
            "- Protocol, blinded personas, Round 1–2 bug ledger & historical RC3 baseline: "
            "[formal/book/AI-AUDIT.md](../formal/book/AI-AUDIT.md)",
            "- **Review model:** Continuous multi-agent blinded adversarial AI review loop "
            "(no human blind-reading gate). Round 1 (4 blinded personas) surfaced concrete "
            "compiler, guide, and `rc4-draft` drafting bugs that were fixed with RED → GREEN "
            "regression tests; open strategic policy tradeoffs remain tracked in Section 3 "
            "and `#30`/`#31`/`#38`/`#61`.",
            "",
        ]
    )
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines))
