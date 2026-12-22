"""Plain-language companion derived from Lean rule parameters and dynamic clause spans."""

import json
from collections.abc import Mapping, Sequence
from dataclasses import asdict, dataclass
from pathlib import Path

from formal.book.compiler import Span, compute_spans, load
from formal.book.grammar import WORDS

HEADLINE = (
    ("Unchanged?", "No public post."),
    ("Monetized changes?", "Share them publicly."),
    ("Shipping copies?", "Give source access."),
)


@dataclass(frozen=True)
class Choice:
    condition: str
    action: str
    next: int | None
    verdict: str = "clear"


@dataclass(frozen=True)
class Step:
    question: str
    section: str
    start: int
    end: int
    choices: tuple[Choice, ...]
    clause_ids: tuple[str, ...] = ()
    excerpt: str = ""


@dataclass(frozen=True)
class GuideOutcome:
    verdict: str
    summary: str
    steps_visited: tuple[int, ...]


# Canonical Scenarios.lean A–H paths through the 12-step guide:
# case -> (0-based choice index per visited step, expected verdict, expected key phrase)
SCENARIO_PATHS: dict[str, tuple[list[int], str, str]] = {
    "A": ([1, 0, 0, 1, 0, 2, 0, 2, 1, 1, 1, 2], "violation", "missed deadline"),
    "B": ([1, 0, 0, 1, 0, 0, 0, 2, 1, 1, 1, 2], "clear", "public fork"),
    "C": ([1, 0, 0, 1, 0, 0, 2, 2, 1, 1, 1, 2], "violation", "no outage grace"),
    "D": ([1, 0, 0, 1, 0, 0, 1, 2, 1, 1, 1, 2], "clear", "within 30 days"),
    "E": ([1, 0, 0, 0, 2, 1, 1, 1, 2], "clear", "for that act only"),
    "F": ([1, 0, 0, 1, 0, 2, 0, 2, 0, 1, 1, 2], "clear", "elected license controls"),
    "G": ([1, 0, 0, 1, 0, 0, 0, 2, 1, 1, 1, 0], "review", "reinstatement"),
    "H": ([1, 0, 0, 1, 0, 0, 0, 2, 2, 1, 0, 2], "review", "withhold secrets"),
}


def _scope_line(version_label: str) -> str:
    return (
        f"For the FastLED Reciprocal License draft {version_label}. Check the "
        "license that came with your copy. "
        "Repeat for each version and activity. The full license controls."
    )


def _validate_rules(rules: Mapping[str, str]) -> None:
    if set(rules) != set(WORDS):
        missing = sorted(set(WORDS) - set(rules))
        extra = sorted(set(rules) - set(WORDS))
        raise ValueError(f"invalid rules for guide (missing={missing}, extra={extra})")
    for key, value in rules.items():
        if value not in WORDS[key]:
            raise ValueError(f"unsupported value {value!r} for rule {key!r}")


def _resolve_lines(
    clause_ids: tuple[str, ...], span_map: Mapping[str, Span]
) -> tuple[int, int, str]:
    matched = [span_map[cid] for cid in clause_ids if cid in span_map]
    if not matched:
        raise ValueError(f"unknown clause IDs in guide step: {clause_ids}")
    start = min(s.start_line for s in matched)
    end = max(s.end_line for s in matched)
    raw = " ".join(matched[0].text.split())
    excerpt = raw[:240] + ("…" if len(raw) > 240 else "")
    return start, end, excerpt


def guide(
    rules: Mapping[str, str],
    spans: Sequence[Span] | None = None,
    version_label: str = "1.0-rc3",
) -> list[Step]:
    """Build the 12-step decision guide directly from validated Lean rules and clause spans."""
    _validate_rules(rules)
    resolved_spans = (
        list(spans)
        if spans is not None
        else compute_spans(load(), dict(rules), rc3_layout=(version_label == "1.0-rc3"))
    )
    span_map = {s.key: s for s in resolved_spans}

    due = WORDS["boundary"][rules["boundary"]]
    choice_word = "first (earliest)" if rules["choice"] == "earliest" else "latest"
    days = rules["interference"]
    holders_word = "Every" if rules["holders"] == "all" else "Any"
    delegate_phrase = (
        " or a fully authorized representative" if rules["delegated"] == "yes" else ""
    )
    fork_base = (
        "with the exact base"
        if rules["fork"] == "exact"
        else "(exact base optional in this edition)"
    )
    patch_desc = (
        "complete diff and description"
        if rules["patch_desc"] == "required"
        else "complete diff (description optional in this edition)"
    )
    fallback_note = (
        "Convenience alone is insufficient."
        if rules["fallback_guard"] == "forbids"
        else "Alternate public locations are permitted even when an official route exists."
    )
    withdraw_action = (
        "There is no outage grace period. Restore access and review the breach. "
        "Reopening the fork cannot erase the gap."
        if rules["withdraw_prohibit"] == "must_not"
        else "Intentional withdrawal is not prohibited in this edition."
    )
    withdraw_verdict = "violation" if rules["withdraw_prohibit"] == "must_not" else "clear"
    charge_phrase = (
        "at most delivery cost" if rules["charge"] == "inclusive" else "less than delivery cost"
    )
    election_phrase = (
        "actual conflicts"
        if rules["election"] == "conflict"
        else "regardless of any conflict"
    )
    omitted_phrase = (
        "this version only"
        if rules["omitted"] == "received"
        else "any later canonical version"
    )
    inclusion_phrase = (
        "Include the full license and complete Exhibit C"
        if rules["inclusion"] == "required"
        else "Exhibit C inclusion is optional at adoption in this edition"
    )
    agent_phrase = (
        "Reading alone adds no agent liability."
        if rules["agent"] == "guidance"
        else "Exhibit C binds reading agents directly in this edition."
    )
    confirm_phrase = (
        "Confirm permission before posting."
        if rules["agent_confirm"] == "must"
        else "Operator confirmation is not required before posting in this edition."
    )
    secrets_phrase = (
        "Withhold secrets and unrelated code."
        if rules["agent_secrets"] == "avoid"
        else "Confidentiality withholding is relaxed in this edition."
    )
    nda_phrase = (
        "A private NDA alone does not qualify."
        if rules["impossibility_nda"] == "is_not"
        else "A private NDA qualifies as impossibility in this edition."
    )
    repeat_phrase = (
        "Repeat violations after notice or willful violations require express written "
        "reinstatement."
        if rules["repeat_writing"] == "unless"
        else "First-notice cures (already compliant or within 30 days) cannot be defeated by "
        "written final termination. Repeat violations or late cures convert to ongoing 60 days "
        "after compliance and written notice of compliance to that Contributor unless explicitly "
        "and finally terminated in writing."
    )
    control_phrase = (
        f"more than {rules['ownership']}%"
        if rules["control"] == "greater"
        else f"at least {rules['ownership']}% (including 50/50 joint ventures)"
    )

    is_rc3 = version_label == "1.0-rc3"
    fork_discover_note = (
        f"Use a public fork of upstream {fork_base}"
        if is_rc3
        else f"Use a discoverable public fork of upstream {fork_base} "
        "(on the default or a clearly identified branch/tag/release, listed in the public fork "
        "network or linked at the Official Reporting Location)"
    )
    secondary_cond = (
        "A recipient elects an eligible secondary license for a qualifying combination "
        "without Exhibit B"
        if is_rc3
        else "You combine under §3.3, or a recipient elects, an eligible secondary license "
        "(without Exhibit B)"
    )
    secondary_scope_note = (
        f"For that recipient and copy, the elected license controls {election_phrase}."
        if is_rc3
        else f"For both the combining distribution and that recipient's copy, the elected "
        f"license controls {election_phrase} — except combining, election, or re-acquisition "
        "never excuses Section 11.3 for Modifications You created, commissioned, or control "
        "prior to or outside a downstream Secondary License election."
    )
    breach_scope_note = (
        "Stop relying on affected rights. Check each contributor. First "
        "non-willful breaches allow provisional reinstatement on compliance."
        if is_rc3
        else "Only grants conditioned on that term (§2.7) terminate (breaches solely of §§11.3, "
        "11.7(a), or both affect copyright only, not patents, even if §§3.1–3.4 are implicated). "
        "Check each contributor. Becoming compliant restores affected rights provisionally."
    )
    tz_note = (
        "Use calendar days at your principal place of business."
        if is_rc3
        else "Use calendar days in the acting entity's principal place of business (or residence "
        "for an individual, or UTC if none). For pre-orders, tied funding, or prepaid "
        "subscriptions received before a version exists or enters monetized use, the deadline "
        "is no later than first deployment, distribution, or monetized use."
    )
    tz_ahead_note = (
        "Publish by that date in the time zone of your principal place of business."
        if is_rc3
        else "Publish by that date (or by first deployment/distribution/monetized use for "
        "pre-orders or prepaid subscriptions) in the acting entity's principal place of business "
        "(or residence for an individual, or UTC if none)."
    )
    sale_cond = (
        "A sale, lease, paid license or other transfer for value of the version "
        "or a product containing it"
        if is_rc3
        else "A sale, lease, paid license or other transfer for value of the version "
        "or a product containing it (excluding intra-group transfers within 'You' and "
        "exclusive internal/supply-chain contractor engagements)"
    )
    funded_cond = (
        "It plays a substantial role in a monetized service, internal process or "
        "specifically funded deliverable"
        if is_rc3
        else "It plays a substantial role in a monetized service, internal process or "
        "specifically funded deliverable (excluding intra-group transfers, exclusive "
        "internal/supply-chain contractor engagements, and bona fide education/research/media "
        "coverage under §11.1(ii))"
    )
    unpaid_cond = (
        "Only unpaid private development, evaluation or unrestricted support"
        if is_rc3
        else "Only unpaid private development, evaluation, unrestricted support, or an "
        "intra-group / exclusive internal/supply-chain contractor engagement or transfer"
    )
    agent_guidance_note = (
        f"{agent_phrase}"
        if is_rc3
        else f"{agent_phrase} Exhibit C creates no additional license conditions, damages, or "
        "remedies beyond Section 11.7(a)."
    )
    mod_boundary_note = (
        "Check that version. Copied code, textual inclusion and macro expansion can count."
        if is_rc3
        else "Check that version. Copying, pasting, amalgamating, or embedding covered source "
        "text counts; ordinary #include/import, public API macro calls, and header "
        "template/inline instantiation during compilation do not."
    )
    outage_cond = (
        "An outside party took it down and no qualifying copy survives"
        if is_rc3
        else "An outside party took it down or an accidental/unintentional outage removed it "
        "and no qualifying copy survives"
    )
    outage_action = (
        f"Republish the same material at another qualifying location within {days} "
        "days of learning about the loss. If late, check breach and reinstatement."
        if is_rc3
        else f"Republish the same material at another qualifying location within {days} "
        "days of learning or receiving written notice. If late, check breach and "
        "reinstatement."
    )
    withdraw_cond = (
        "I deliberately hid or deleted the only copy"
        if is_rc3
        else "I deliberately hid, deleted, or rewrote history to erase the only copy"
    )

    def make_step(
        question: str,
        section: str,
        clause_ids: tuple[str, ...],
        choices: tuple[Choice, ...],
    ) -> Step:
        start, end, excerpt = _resolve_lines(clause_ids, span_map)
        return Step(
            question=question,
            section=section,
            start=start,
            end=end,
            choices=choices,
            clause_ids=clause_ids,
            excerpt=excerpt,
        )

    return [
        make_step(
            "Did you change the covered code?",
            "§§1, 11.2",
            ("11.2", "11.2.boundary"),
            (
                Choice(
                    "I used it unchanged or only called its API from separate files",
                    "No public posting required for this use, even commercially. Your independent "
                    "files can stay private.",
                    7,
                    "clear",
                ),
                Choice(
                    "I changed a covered file or put covered code in another file",
                    mod_boundary_note,
                    1,
                    "clear",
                ),
                Choice(
                    "I am unsure where the boundary falls",
                    "Review the affected files before relying on the exception. Check "
                    "delivery separately.",
                    7,
                    "review",
                ),
            ),
        ),
        make_step(
            "Who made or controls this version?",
            "§§1.14, 11.1",
            ("1.14", "11.1.event", "11.1.transfers"),
            (
                Choice(
                    "I made, commissioned or control the changes",
                    f"Control includes management power or {control_phrase} ownership. "
                    "Check what you receive in return, even if no copy changes hands.",
                    2,
                    "clear",
                ),
                Choice(
                    "I only resell someone else's work and did none of those things",
                    "Resale alone creates no new public posting duty for you.",
                    7,
                    "clear",
                ),
                Choice(
                    "Ownership, commissioning or control is unclear",
                    "Get the facts reviewed before commercial use.",
                    7,
                    "review",
                ),
            ),
        ),
        make_step(
            "What is the version used for?",
            "§11.1",
            ("11.1.material", "11.1.transfers"),
            (
                Choice(
                    sale_cond,
                    "Even a small payment or entitlement to payment counts.",
                    3,
                    "clear",
                ),
                Choice(
                    funded_cond,
                    "Check paid, sponsored or ad-supported work. A retired tool can still count.",
                    3,
                    "clear",
                ),
                Choice(
                    unpaid_cond,
                    "No public post yet. An internal or exclusive contractor transfer alone "
                    "does not trigger one. Recheck later uses.",
                    7,
                    "clear",
                ),
                Choice(
                    "Only genuine teaching, research, discussion or media coverage",
                    "The exemption can cover tuition or general ads. If you sell usable code, "
                    "access or a qualifying commercial output, use the commercial branch "
                    "instead.",
                    7,
                    "clear",
                ),
                Choice(
                    "Something else or the contribution is unclear",
                    "Check the definitions before assuming an exemption. A customer being a "
                    "school is insufficient.",
                    7,
                    "review",
                ),
            ),
        ),
        make_step(
            "Do you have separate written permission for this act?",
            "§11.3(g)",
            ("11.3(g)",),
            (
                Choice(
                    f"{holders_word} necessary rightsholder{delegate_phrase} granted it",
                    "Skip public return for that act only. Check every other act and version "
                    "separately.",
                    7,
                    "clear",
                ),
                Choice(
                    "No, or I only have oral or incomplete permission",
                    "Use the ordinary public return rule. Maintaining the license text gives "
                    "no grant authority.",
                    4,
                    "clear",
                ),
                Choice(
                    "The scope or authority is uncertain",
                    "Get review even if you already published. Check the ordinary route in "
                    "the meantime.",
                    4,
                    "review",
                ),
            ),
        ),
        make_step(
            "Where can you publish the complete source?",
            "§§11.1, 11.3(b–c)",
            ("11.3(b)", "11.3(c).fallback"),
            (
                Choice(
                    "A usable official repository or reporting location exists",
                    f"{fork_discover_note}, a public pull request "
                    "preserving the full source or a reconstructable delta against an exact "
                    f"commit, or an official public patch report with exact base, {patch_desc}. "
                    "A qualifying fork needs no separate alert. Preserve complete Exhibit C "
                    "(§11.7(a)) with the public source-location mechanism.",
                    5,
                    "clear",
                ),
                Choice(
                    "Neither official route is usable",
                    "Publish the same complete material at another stable public location. "
                    f"{fallback_note} Preserve complete Exhibit C (§11.7(a)) with that "
                    "public source-location mechanism.",
                    5,
                    "clear",
                ),
                Choice(
                    "I cannot establish a usable route",
                    "Resolve the route before proceeding. A private upload or buyer-only "
                    "download cannot substitute for public access.",
                    5,
                    "violation",
                ),
            ),
        ),
        make_step(
            "Was the complete version public in time?",
            "§11.3(a–c)",
            ("11.3", "11.3(c).fallback"),
            (
                Choice(
                    f"Yes, {due} the {choice_word} qualifying event date",
                    f"{tz_note} A qualifying "
                    "repository public since development began can count.",
                    6,
                    "clear",
                ),
                Choice(
                    f"The {choice_word} event is still ahead",
                    f"{tz_ahead_note} Include build instructions, scripts, configuration and "
                    "dependency versions. Test reconstruction and public access.",
                    6,
                    "clear",
                ),
                Choice(
                    "No, or the source was incomplete, gated or late",
                    "Pause affected acts. Correct the gap and check reinstatement. Later "
                    "publication does not erase a missed deadline.",
                    6,
                    "violation",
                ),
            ),
        ),
        make_step(
            "Does the complete source stay public?",
            "§11.3(d–f)",
            ("11.3(d)", "11.3(f)"),
            (
                Choice(
                    "Yes, or I am planning publication",
                    "Keep it readable without payment or login, cloneable and forkable where "
                    "supported. Before removing a fork, verify full merger or an "
                    "independently complete pull request. Keep unmerged changes public.",
                    7,
                    "clear",
                ),
                Choice(
                    outage_cond,
                    outage_action,
                    7,
                    "clear",
                ),
                Choice(
                    withdraw_cond,
                    withdraw_action,
                    7,
                    withdraw_verdict,
                ),
                Choice(
                    "Access failed or I cannot verify what happened",
                    "Check the history and surviving copies. One failed fetch does not "
                    "establish intentional withdrawal.",
                    7,
                    "review",
                ),
            ),
        ),
        make_step(
            "Are you giving anyone copies?",
            "§§3.1–3.4, 11.3(h)",
            ("3", "3.4.notices"),
            (
                Choice(
                    "I do not give anyone a copy",
                    "No recipient delivery step for this use. Keep any public posting duties "
                    "above and preserve complete Exhibit C (§11.7(a)) with any Section 11.3 "
                    "source-location mechanism.",
                    9,
                    "clear",
                ),
                Choice(
                    "I give people source only",
                    "Pass on the complete license, identify the terms and tell recipients how "
                    "to get them. Preserve source rights and notices.",
                    8,
                    "clear",
                ),
                Choice(
                    "I ship a binary, device or both source and binary",
                    "Give recipients timely, reasonable access to the covered source and "
                    f"instructions to get it. Charge {charge_phrase}. Preserve source "
                    "rights even under different binary terms. A public link alone is "
                    "insufficient without telling recipients.",
                    8,
                    "clear",
                ),
                Choice(
                    "I am unsure whether a transfer counts",
                    "Review delivery separately, including contractor transfers and free copies.",
                    8,
                    "review",
                ),
            ),
        ),
        make_step(
            "Which distribution terms apply?",
            "§§3, 11.6–11.7",
            ("11.6", "11.7(c)"),
            (
                Choice(
                    secondary_cond,
                    f"{secondary_scope_note} "
                    "Keep notices as far as permitted. Prior breaches remain.",
                    9,
                    "clear",
                ),
                Choice(
                    "Ordinary license distribution, including a larger work",
                    f"{inclusion_phrase} with source and "
                    "source-location mechanisms. Keep existing notices except necessary "
                    "factual corrections. Independent files can use other terms.",
                    9,
                    "clear",
                ),
                Choice(
                    "I need another exception or extra terms",
                    "Keep ordinary delivery and Exhibit C duties unless an exception applies. "
                    "Get review. Offer support or warranties only on your own behalf. Do not "
                    "restrict recipients' source rights.",
                    9,
                    "review",
                ),
            ),
        ),
        make_step(
            "Are you adopting this license for a project?",
            "§10.2, §11.7 and Exhibits A–C",
            ("11.7", "C.conflicts"),
            (
                Choice(
                    "I am adopting the draft",
                    "Confirm your authority. Specify the version (omission defaults to "
                    f"{omitted_phrase}) and official locations, preserve the generic Exhibit C "
                    "and use Exhibit A or the permitted identifier. Check Exhibit B before "
                    "blocking secondary licensing.",
                    10,
                    "clear",
                ),
                Choice(
                    "I am using an existing project",
                    f"Check the version offered with your copy (omission defaults to "
                    f"{omitted_phrase}).",
                    10,
                    "clear",
                ),
            ),
        ),
        make_step(
            "Is an AI agent preparing changes?",
            "Exhibit C",
            ("C", "C.conflicts"),
            (
                Choice(
                    "An agent is preparing changes",
                    f"{agent_guidance_note} Identify the base, preserve notices, prepare the "
                    f"patch and warn before monetization. {confirm_phrase} {secrets_phrase} "
                    "Escalate conflicts.",
                    11,
                    "clear",
                ),
                Choice("No agent is involved", "Keep the obligations already identified.", 11),
            ),
        ),
        make_step(
            "Is there a breach, dispute or other obstacle?",
            "§§4–5",
            ("4", "5.3"),
            (
                Choice(
                    "I missed a condition",
                    f"{breach_scope_note} "
                    f"Check the {rules['notice']}-day notice and {rules['cure']}-day cure "
                    f"rules. {repeat_phrase}",
                    None,
                    "review",
                ),
                Choice(
                    "A law, court order, patent claim or dispute is involved",
                    "Get review. Comply as far as possible and document legally blocked terms "
                    f"as required. {nda_phrase} Patent litigation can affect grants.",
                    None,
                    "review",
                ),
                Choice(
                    "No known obstacle",
                    "Follow every applicable step above. Recheck when the version, use, "
                    "recipient or public access changes.",
                    None,
                    "clear",
                ),
            ),
        ),
    ]


def walk_path(tree: Sequence[Step], choices: Sequence[int]) -> GuideOutcome:
    """Walk a concrete choice sequence through the guide and aggregate its verdict."""
    index: int | None = 0
    actions: list[str] = []
    visited: list[int] = []
    verdict = "clear"
    # Step 9 choice 0 (Secondary License election) displaces an earlier public-return violation
    # for the recipient's distribution of that copy (§11.6, Case F).
    for option in choices:
        if index is None:
            raise ValueError("path continued past end of guide")
        visited.append(index)
        choice = tree[index].choices[option]
        actions.append(choice.action)
        if index == 8 and option == 0 and verdict == "violation":
            verdict = "clear"
        elif choice.verdict == "violation":
            verdict = "violation"
        elif choice.verdict == "review" and verdict != "violation":
            verdict = "review"
        index = choice.next
    if index is not None:
        raise ValueError(f"path terminated early at step {index}")
    return GuideOutcome(verdict=verdict, summary=" ".join(actions), steps_visited=tuple(visited))


NOTES = (
    "Public means stable access without payment, login or approval. Include everything needed "
    "to rebuild the covered part, including scripts, configuration and dependency versions. "
    "Separate private material and secrets without removing required covered code. "
    "If that is impossible, stop and seek review before posting.",
    "Check the actual grant and version. Earlier licenses remain in place. This license does not "
    "give blanket patent or trademark rights. Read §§6–10 for warranty exclusions, liability, "
    "disputes and version choices.",
)


def markdown(
    tree: list[Step],
    version_label: str = "1.0-rc3",
    license_href: str = "../LICENSE",
) -> str:
    tag = version_label.upper().replace("1.0-", "")
    cov_href = "COVERAGE.md" if license_href == "../LICENSE" else "../COVERAGE.md"
    lines = [
        f"# {tag} in three seconds",
        "\n".join(f"- **{label}** {action}" for label, action in HEADLINE),
        _scope_line(version_label),
        "## Follow the chain",
        "Choose the first matching row in each step. Keep earlier duties as you go. "
        "If a fact is unclear, get review before relying on an exception.",
        "For example, selling a device with the unchanged library skips public posting "
        "but still requires giving buyers source access and instructions.",
    ]
    for i, step in enumerate(tree, 1):
        lines.append(f"### {i}. {step.question}")
        rows: list[str] = []
        for j, choice in enumerate(step.choices):
            label = "IF" if j == 0 else "ELSE" if j == len(step.choices) - 1 else "ELSE IF"
            dest = (
                f"[Step {choice.next + 1}](#step-{choice.next + 1})"
                if choice.next is not None
                else "End"
            )
            rows.append(f"| **{label}** {choice.condition} | {choice.action} | {dest} |")
        lines[-1] = f'<a id="step-{i}"></a>\n\n' + lines[-1]
        lines.append("| If this fits | Then | Next |\n|---|---|---|\n" + "\n".join(rows))
        lines.append(f"[{step.section}]({license_href}#L{step.start}-L{step.end})")
    lines.extend(
        [
            "## What to include and what to check",
            *NOTES,
            f"[Full draft]({license_href}) · [Clause coverage]({cov_href}) · "
            "[Interactive checklist (GitHub Pages)](https://fastled.github.io/license/DECISION.html)",
        ]
    )
    return "\n\n".join(lines) + "\n"


def interactive(tree: list[Step], version_label: str = "1.0-rc3") -> str:
    template = Path("formal/book/guide.html").read_text(encoding="utf8")
    data = json.dumps([asdict(step) for step in tree], ensure_ascii=False).replace("<", r"\u003c")
    tag = version_label.upper().replace("1.0-", "")
    return (
        template.replace("@@STEPS@@", data)
        .replace("@@EDITION@@", tag)
        .replace(
            "@@HEADLINE@@",
            "".join(f"<div><b>{label}</b> {action}</div>" for label, action in HEADLINE),
        )
        .replace("@@SCOPE@@", _scope_line(version_label))
        .replace("@@NOTES@@", "</p><p>".join(NOTES))
    )
