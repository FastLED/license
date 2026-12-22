"""Multi-edition compilation, backwards-compatibility invariants, and semantic diffs."""

import difflib
from collections.abc import Mapping
from dataclasses import dataclass, replace
from pathlib import Path

from formal.book.compiler import (
    PIN,
    Span,
    assemble,
    compute_spans,
    load,
    verify_structure,
)
from formal.book.grammar import WORDS, Node
from formal.book.trace import TERMS

SLOT_IMPACT: dict[str, tuple[str, str, str]] = {
    "control": ("Grants.controls / controlAgreement", "§§1–2 control boundary", "Step 2"),
    "ownership": ("Grants.controls / controlAgreement", "§§1–2 50% vs 50.01%", "Step 2"),
    "grant": ("Grants.grantEffective / grantAgreement", "§§1–2 first-distribution date", "Step 10"),
    "patent_removed": (
        "Grants.patentScope / patentScopeAgreement",
        "§§1–2 patent exclusions",
        "Step 12",
    ),
    "patent_combo": (
        "Grants.patentScope / patentScopeAgreement",
        "§§1–2 combination exclusion",
        "Step 12",
    ),
    "patent_absent": (
        "Grants.patentScope / patentScopeAgreement",
        "§§1–2 independent infringement",
        "Step 12",
    ),
    "track": ("Grants.grantConditions / trackAgreement", "Case A (copyright vs patent)", "Step 8"),
    "source_restrict": (
        "Distribution.sourceTerms / sourceTermsAgreement",
        "Case A/B source rights",
        "Step 8",
    ),
    "source": (
        "Distribution.executableTerms / deliveryAgreement",
        "Case A/B buyer source",
        "Step 8",
    ),
    "charge": (
        "Distribution.executableTerms / deliveryAgreement",
        "§§3–5 cost ceiling",
        "Step 8",
    ),
    "exec_rights": (
        "Distribution.executableTerms / execRightsAgreement",
        "Case A/B binary terms",
        "Step 8",
    ),
    "notice_alter": (
        "Distribution.noticeChange / noticeChangeAgreement",
        "§§3–5 notice integrity",
        "Step 9",
    ),
    "impossibility_nda": (
        "Distribution.impossibility / impossibilityAgreement",
        "§§3.3–4 NDA vs statute",
        "Step 12",
    ),
    "notice": ("Remedies.firstCure / cureAgreement", "Case G (day 60/61 notice)", "Step 12"),
    "cure": ("Remedies.firstCure / cureAgreement", "Case G (day 51/52 cure)", "Step 12"),
    "repeat_writing": (
        "Remedies.cureStatus / cureStatusAgreement",
        "Case G (repeat/willful)",
        "Step 12",
    ),
    "patent_defenses": (
        "Remedies.patentTermination / patentTerminationAgreement",
        "Case G (counterclaims)",
        "Step 12",
    ),
    "patent_scope_term": (
        "Remedies.contributorStatus / contributorStatusAgreement",
        "Case G (all Contributors)",
        "Step 12",
    ),
    "survival": (
        "Remedies.survives / survivalAgreement",
        "Case G (end-user survival)",
        "Step 12",
    ),
    "omitted": (
        "Grants.versionAllowed / versionAgreement",
        "§§9–10 default version",
        "Step 10",
    ),
    "incompat_attach": (
        "Grants.incompatibilityNotice / incompatNoticeAgreement",
        "Exhibits A–B carriage",
        "Step 10",
    ),
    "service_material": (
        "Reciprocity.trigger / triggerAgreement",
        "Case B (service materiality)",
        "Step 3",
    ),
    "internal_material": (
        "Reciprocity.trigger / triggerAgreement",
        "§11.1 internal tool trigger",
        "Step 3",
    ),
    "funding_material": (
        "Reciprocity.trigger / triggerAgreement",
        "§11.1 tied funding trigger",
        "Step 3",
    ),
    "exclusions_polarity": (
        "Reciprocity.trigger / triggerAgreement",
        "Case B (exemptions i–iii)",
        "Step 3",
    ),
    "cond_polarity": (
        "Reciprocity.assess / conditionNecessityAgreement",
        "Case A (public condition)",
        "Step 6",
    ),
    "boundary": (
        "Reciprocity.assess / initialAgreement",
        "Case A/B (deadline boundary)",
        "Step 6",
    ),
    "choice": (
        "Reciprocity.assess / initialAgreement",
        "Case B (earliest vs latest)",
        "Step 6",
    ),
    "route": ("Reciprocity.assess / initialAgreement", "Case B (official routes)", "Step 5"),
    "fork": ("Reciprocity.qualifies / forkAgreement", "Case B (fork exact base)", "Step 5"),
    "patch_desc": (
        "Reciprocity.qualifies / qualifiesAgreement",
        "§11.3(c)(iii) patch description",
        "Step 5",
    ),
    "fallback_guard": (
        "Reciprocity.qualifies / qualifiesAgreement",
        "§11.3(c) fallback guard",
        "Step 5",
    ),
    "withdraw_prohibit": (
        "Reciprocity.continuity / withdrawalAgreement",
        "Case C (intentional loss)",
        "Step 7",
    ),
    "interference": (
        "Reciprocity.continuity / availabilityAgreement",
        "Case D (day 52/53 outage)",
        "Step 7",
    ),
    "holders": (
        "Reciprocity.underAuthority / permissionAgreement",
        "Case E (all holders)",
        "Step 4",
    ),
    "delegated": (
        "Reciprocity.underAuthority / permissionAgreement",
        "Case E (delegated writer)",
        "Step 4",
    ),
    "election": (
        "Reciprocity.displaced / electionAgreement",
        "Case F (Secondary License)",
        "Step 9",
    ),
    "inclusion": ("Notice.noticeDuty / dutyAgreement", "Case H (Exhibit C duty)", "Step 9"),
    "agent": ("Notice.noticeDuty / dutyAgreement", "Case H (agent non-party)", "Step 11"),
    "agent_confirm": ("Notice.advise / adviseAgreement", "Case H (operator confirm)", "Step 11"),
    "agent_secrets": ("Notice.advise / adviseAgreement", "Case H (secret withholding)", "Step 11"),
}

IDENTITY_UNITS = frozenset(
    {"title", "identifier", "status", "A.only", "A.later", "A.default", "B.text"}
)

RC4_POLISH_OVERRIDES: dict[str, str] = {
    "logo": (
        "+------------------------------------------------------------------------+\n"
        "|                   FASTLED RECIPROCAL LICENSE (DRAFT)                   |\n"
        "+------------------------------------------------------------------------+\n\n"
    ),
    "authority": (
        "This License is reusable license text. A person with sufficient rights may\n"
        "apply it to any software by attaching the notice in Exhibit {{ref:A}}.\n"
        "Publishing, maintaining, or copying this License does not itself make anyone\n"
        "a copyright owner, licensor, separate-permission grantor, or enforcement\n"
        "claimant for software that an adopting project places under it.\n\n"
    ),
    "guide.routes": (
        "When an adopting project identifies an Upstream Repository or Official\n"
        "Reporting Location, You may satisfy Section {{ref:11.3(c)}} using any one of:\n\n"
    ),
    "guide.fork": "* A public pull request preserving the complete source or exact-base delta;\n",
    "guide.change": (
        "* A Publicly Available fork of the Upstream Repository identifying the\n"
        "  exact upstream base; or\n"
    ),
    "guide.submit": (
        "* A reproducible public patch report at the Official Reporting Location.\n"
        "  If no usable official location exists, publish the complete Compliance\n"
        "  Source at another Publicly Available location no later than the first\n"
        "  Monetization Event.\n\n"
    ),
    "1": (
        "1. Definitions\n"
        "--------------\n\n"
        "Additional Reciprocal Terms definitions appear in Section {{ref:11.1}}.\n\n"
    ),
    "3.3.larger": (
        "{{actor:licensee}} {{modal:permit}} create and {{action:distribute}} a "
        "{{scope:larger}} under terms of {{actor:possessive}} choice,\n"
        "provided that {{actor:licensee}} also comply with the requirements of this "
        "License for\n"
        "the {{scope:covered}}. If the {{scope:larger}} combines {{scope:covered}} "
        "with a work\n"
        "governed by one or more Secondary Licenses, and the {{scope:covered}} is not\n"
        "Incompatible With Secondary Licenses, this License permits {{actor:licensee}} "
        "to\n"
        "additionally {{action:distribute}} that {{scope:covered}} under those "
        "Secondary\n"
        "License(s). A {{actor:recipient}} of the {{scope:larger}} {{modal:permit}} "
        "then further {{action:distribute}} the\n"
        "{{scope:covered}} under either this License or those Secondary License(s).\n"
        "Section {{ref:11.6}} controls conflicts following that election.\n\n"
    ),
    "11.1(ii)": (
        "(ii)  bona fide teaching, learning, scholarship, academic research,\n"
        "      classroom demonstration, or public discussion, review, or depiction\n"
        "      of the software in social media or other media. This exclusion\n"
        "      applies even {{when:when}} an institution charges tuition, "
        "participants\n"
        "      receive salaries, or the activity receives general sponsorship or\n"
        "      advertising revenue. However, it does not apply if the activity\n"
        "      sells or provides for consideration usable {{scope:modified}},\n"
        "      access to it, or a non-educational commercial product, service, or\n"
        "      deliverable that it Materially Enables; and\n\n"
    ),
    "11.3(b)": (
        "(b) Standing compliance. Suppose {{actor:licensee}} develop "
        "{{scope:modified}} in a\n"
        "    repository that is Publicly Available continuously from the start of\n"
        "    development through the date of a Monetization Event and identifies\n"
        "    the exact upstream source, commit, or release. Then {{actor:licensee}} "
        "satisfy\n"
        "    this Section for every version whose complete Compliance Source is\n"
        "    contained in that repository as of that date, {{except:subject}} the\n"
        "    upstream-first rule in Section {{ref:11.3(c)}}.\n\n"
    ),
    "11.3(c)(iii)": (
        "    (iii) Public patch report. Publishing at the Official Reporting\n"
        "         Location a public report that identifies the exact upstream\n"
        "         commit or release used as the base and contains a complete patch\n"
        "         or unified diff, {{rule:patch_desc}} of the\n"
        "         Modifications. The base and patch {{modal:require}} reconstruct "
        "the\n"
        "         complete Compliance Source deterministically.\n\n"
    ),
    "11.3(e)": (
        "(e) Third-party interference. This paragraph applies if a submission made\n"
        "    under Section {{ref:11.3(c)}} is blocked, removed, or rendered "
        "inaccessible by\n"
        "    a person other than {{actor:licensee}}, is rejected so that the complete "
        "material\n"
        "    cannot remain Publicly Available, or becomes unavailable with its\n"
        "    official location or host for reasons outside {{actor:possessive}} "
        "control. In\n"
        "    that case, {{actor:licensee}} remain compliant by republishing the same "
        "complete\n"
        "    material at another Publicly Available location {{when:within}}\n"
        "    {{rule:interference}} {{when:after}} becoming aware of the interference "
        "or\n"
        "    unavailability. Rejection or closure does not require republication\n"
        "    while the complete material remains Publicly Available. There is no\n"
        "    breach during that outside-control window. No act or omission of the\n"
        "    license-text repository, an Upstream Repository, an Official Reporting\n"
        "    Location, or their maintainers places {{actor:licensee}} in breach by "
        "itself.\n\n"
    ),
    "11.3(g)": (
        "(g) Separate permission. This Section does not apply to acts separately\n"
        "    authorized in writing by {{rule:holders}} rightsholder whose\n"
        "    permission is necessary for those\n"
        "    acts{{rule:delegated}}.\n"
        "    No rightsholder is required to offer separate permission, and\n"
        "    publishing or maintaining this License text supplies no such\n"
        "    authority.\n\n"
    ),
    "A.later": (
        "  License Version: FastLED Reciprocal License 1.0-rc4-draft\n"
        "                   or any later canonical version\n\n"
    ),
    "A.default": (
        'If the License Version line is omitted, "1.0-rc4-draft only" applies\n'
        "under Section 10.2. The repository lines may be omitted only when the\n"
        "project has no usable public repository or reporting mechanism.\n\n"
    ),
}


@dataclass(frozen=True)
class Edition:
    id: str
    version_label: str
    spdx_id: str
    rc3_layout: bool
    pinned_sha: str | None
    output_dir: Path
    rule_overrides: Mapping[str, str]


@dataclass(frozen=True)
class CompiledEdition:
    edition: Edition
    book: list[Node]
    rules: dict[str, str]
    text: str
    spans: list[Span]


@dataclass(frozen=True)
class CompatReport:
    ok: bool
    violations: tuple[str, ...]
    warnings: tuple[str, ...]


EDITIONS: dict[str, Edition] = {
    "rc3": Edition(
        id="rc3",
        version_label="1.0-rc3",
        spdx_id="LicenseRef-FastLED-Reciprocal-1.0-rc3",
        rc3_layout=True,
        pinned_sha=PIN,
        output_dir=Path("generated"),
        rule_overrides={},
    ),
    "rc4-draft": Edition(
        id="rc4-draft",
        version_label="1.0-rc4-draft",
        spdx_id="LicenseRef-FastLED-Reciprocal-1.0-rc4-draft",
        rc3_layout=False,
        pinned_sha=None,
        output_dir=Path("generated/rc4-draft"),
        rule_overrides={},
    ),
}


def apply_edition_identity(book: list[Node], edition: Edition) -> list[Node]:
    """Stamp distinct candidate identity and readability polish on non-RC3 editions."""
    if edition.id == "rc3":
        return book
    suffix = edition.version_label.removeprefix("1.0")
    out: list[Node] = []
    for node in book:
        if node.key in RC4_POLISH_OVERRIDES:
            body = RC4_POLISH_OVERRIDES[node.key]
            out.append(replace(node, body=body))
        elif node.key in IDENTITY_UNITS:
            body = (
                node.body.replace("LicenseRef-FastLED-Reciprocal-1.0-rc3", edition.spdx_id)
                .replace("1.0-rc3", edition.version_label)
                .replace('"-rc3"', f'"{suffix}"')
            )
            if node.key == "title":
                lines = body.rstrip("\n").splitlines()
                if len(lines) >= 2 and set(lines[1]) == {"="}:
                    lines[1] = "=" * len(lines[0])
                    body = "\n".join(lines) + "\n\n"
            out.append(replace(node, body=body))
        else:
            out.append(node)
    return out


def build_edition(
    edition: Edition,
    base_rules: Mapping[str, str],
    book: list[Node] | None = None,
) -> CompiledEdition:
    """Compile and structurally verify any registered edition."""
    rules = dict(base_rules) | dict(edition.rule_overrides)
    raw_book = load() if book is None else book
    stamped = apply_edition_identity(raw_book, edition)
    text = assemble(stamped, rules, rc3_layout=edition.rc3_layout)
    verify_structure(stamped, text, rules, rc3_layout=edition.rc3_layout)
    spans = compute_spans(stamped, rules, rc3_layout=edition.rc3_layout)
    return CompiledEdition(edition=edition, book=stamped, rules=rules, text=text, spans=spans)


def check_compatibility(
    base: CompiledEdition,
    target: CompiledEdition,
    allow_breaking: frozenset[str] = frozenset(),
) -> CompatReport:
    """Enforce human-readable backwards-compatibility invariants between editions."""
    violations: list[str] = []
    warnings: list[str] = []

    base_keys = [n.key for n in base.book]
    target_keys = {n.key for n in target.book}
    for key in base_keys:
        if key not in target_keys and key not in allow_breaking:
            violations.append(f"removed or renumbered clause unit: {key}")

    live_spans = compute_spans(
        target.book, target.rules, rc3_layout=target.edition.rc3_layout
    )
    span_by_key = {s.key: s for s in live_spans}
    for term, owner in TERMS.items():
        if owner in allow_breaking:
            continue
        span = span_by_key.get(owner)
        if span is None:
            violations.append(f"defined term {term!r} owner unit {owner!r} is missing")
        elif f'"{term}"' not in span.text:
            violations.append(f"defined term {term!r} renamed or removed from {owner}")

    if target.edition.spdx_id not in target.text:
        violations.append(f"missing expected SPDX identifier {target.edition.spdx_id}")
    for exhibit in ("Exhibit A -", "Exhibit B -", "Exhibit C -"):
        if exhibit not in target.text:
            violations.append(f"missing required exhibit header {exhibit!r}")

    if target.edition.id != "rc3":
        if "1.0-rc3" in target.text or "LicenseRef-FastLED-Reciprocal-1.0-rc3" in target.text:
            violations.append(
                f"edition {target.edition.id!r} recycles frozen 1.0-rc3 identifier "
                "(violates PROVENANCE.md)"
            )

    changed_rules = [k for k in base.rules if base.rules[k] != target.rules.get(k)]
    if changed_rules:
        warnings.append(
            f"{len(changed_rules)} Lean normative rule(s) changed: {', '.join(changed_rules)}"
        )

    return CompatReport(ok=not violations, violations=tuple(violations), warnings=tuple(warnings))


def diff_editions(base: CompiledEdition, target: CompiledEdition) -> str:
    """Render a human-readable semantic + textual changelog between two editions."""
    compat = check_compatibility(base, target)
    lines: list[str] = [
        f"# Edition diff: `{base.edition.id}` → `{target.edition.id}`",
        "",
        "## Backwards compatibility",
        "",
        f"- Status: **{'PASS' if compat.ok else 'FAIL'}**",
    ]
    for v in compat.violations:
        lines.append(f"- Violation: {v}")
    for w in compat.warnings:
        lines.append(f"- Notice: {w}")

    changed_rules = [
        (slot, base.rules[slot], target.rules[slot])
        for slot in WORDS
        if base.rules.get(slot) != target.rules.get(slot)
    ]
    lines.extend(["", "## Lean rule changes", ""])
    if not changed_rules:
        lines.append("No Lean normative rule values changed.")
    else:
        lines.extend(
            [
                "| Slot | Old (`"
                + base.edition.id
                + "`) | New (`"
                + target.edition.id
                + "`) | English change |",
                "| --- | --- | --- | --- |",
            ]
        )
        for slot, old_v, new_v in changed_rules:
            old_en = WORDS[slot][old_v]
            new_en = WORDS[slot][new_v]
            lines.append(f"| `{slot}` | `{old_v}` | `{new_v}` | `{old_en}` → `{new_en}` |")

    base_spans = {s.key: s.text for s in base.spans}
    target_spans = {s.key: s.text for s in target.spans}
    all_keys = list(dict.fromkeys([*base_spans, *target_spans]))
    changed_clauses = [k for k in all_keys if base_spans.get(k) != target_spans.get(k)]

    lines.extend(["", "## Affected clauses", ""])
    if not changed_clauses:
        lines.append("No clause text changed.")
    else:
        for key in changed_clauses:
            old_lines = base_spans.get(key, "").splitlines(keepends=True)
            new_lines = target_spans.get(key, "").splitlines(keepends=True)
            udiff = "".join(
                difflib.unified_diff(
                    old_lines,
                    new_lines,
                    fromfile=f"{base.edition.id}/{key}",
                    tofile=f"{target.edition.id}/{key}",
                    n=1,
                )
            ).rstrip()
            lines.extend([f"### `{key}`", "", "```diff", udiff, "```", ""])

    lines.extend(["## Affected scenarios & predicates", ""])
    if not changed_rules:
        lines.append("No Lean scenario verdicts affected by rule parameter changes.")
    else:
        for slot, _, _ in changed_rules:
            pred, scen, _step = SLOT_IMPACT[slot]
            lines.append(f"- `{slot}` → `{pred}` ({scen})")

    lines.extend(["", "## Affected quickstart steps", ""])
    if not changed_rules:
        lines.append("No quickstart decision branches affected.")
    else:
        steps = list(dict.fromkeys(SLOT_IMPACT[slot][2] for slot, _, _ in changed_rules))
        for step in steps:
            slots = [slot for slot, _, _ in changed_rules if SLOT_IMPACT[slot][2] == step]
            lines.append(f"- **{step}**: {', '.join(f'`{s}`' for s in slots)}")

    return "\n".join(lines).rstrip() + "\n"
