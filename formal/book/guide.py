"""Plain-language companion to RC3. This reading aid makes no legal verdicts."""

import json
from dataclasses import asdict, dataclass
from pathlib import Path

from formal.book.grammar import WORDS

HEADLINE = (
    ("Unchanged?", "No public post."),
    ("Monetized changes?", "Share them publicly."),
    ("Shipping copies?", "Give source access."),
)
SCOPE = (
    "For the FastLED Reciprocal License draft RC3. Check the "
    "license that came with your copy. "
    "Repeat for each version and activity. The full license controls."
)


@dataclass(frozen=True)
class Choice:
    condition: str
    action: str
    next: int | None


@dataclass(frozen=True)
class Step:
    question: str
    section: str
    start: int
    end: int
    choices: tuple[Choice, ...]


def guide(rules: dict[str, str]) -> list[Step]:
    # A policy change requires conscious review of every shortcut and branch.
    expected = dict(
        control="greater",
        ownership="50",
        grant="inclusive",
        track="copyright",
        source="3.1",
        charge="inclusive",
        notice="60",
        cure="30",
        survival="strict",
        omitted="received",
        boundary="inclusive",
        choice="earliest",
        route="11.3(c)",
        fork="exact",
        interference="30",
        holders="all",
        delegated="yes",
        election="conflict",
        inclusion="required",
        agent="guidance",
    )
    if rules != expected:
        raise ValueError("review the quick guide for this edition")
    due = WORDS["boundary"][rules["boundary"]]
    days = rules["interference"]
    return [
        Step(
            "Did you change the covered code?",
            "§§1, 11.2",
            583,
            596,
            (
                Choice(
                    "I used it unchanged or only called its API from separate files",
                    "No public posting required for this use, even commercially. Your independent "
                    "files can stay private.",
                    7,
                ),
                Choice(
                    "I changed a covered file or put covered code in another file",
                    "Check that version. Copied code, textual inclusion and macro expansion "
                    "can count.",
                    1,
                ),
                Choice(
                    "I am unsure where the boundary falls",
                    "Review the affected files before relying on the exception. Check "
                    "delivery separately.",
                    7,
                ),
            ),
        ),
        Step(
            "Who made or controls this version?",
            "§11.1",
            531,
            575,
            (
                Choice(
                    "I made, commissioned or control the changes",
                    "Check what you receive in return, even if no copy changes hands.",
                    2,
                ),
                Choice(
                    "I only resell someone else's work and did none of those things",
                    "Resale alone creates no new public posting duty for you.",
                    7,
                ),
                Choice(
                    "Ownership, commissioning or control is unclear",
                    "Get the facts reviewed before commercial use.",
                    7,
                ),
            ),
        ),
        Step(
            "What is the version used for?",
            "§11.1",
            523,
            575,
            (
                Choice(
                    "A sale, lease, paid license or other transfer for value of the version "
                    "or a product containing it",
                    "Even a small payment or entitlement to payment counts.",
                    3,
                ),
                Choice(
                    "It plays a substantial role in a monetized service, internal process or "
                    "specifically funded deliverable",
                    "Check paid, sponsored or ad-supported work. A retired tool can still count.",
                    3,
                ),
                Choice(
                    "Only unpaid private development, evaluation or unrestricted support",
                    "No public post yet. An internal or exclusive contractor transfer alone "
                    "does not trigger one. Recheck later uses.",
                    7,
                ),
                Choice(
                    "Only genuine teaching, research, discussion or media coverage",
                    "The exemption can cover tuition or general ads. If you sell usable code, "
                    "access or a qualifying commercial output, use the commercial branch "
                    "instead.",
                    7,
                ),
                Choice(
                    "Something else or the contribution is unclear",
                    "Check the definitions before assuming an exemption. A customer being a "
                    "school is insufficient.",
                    7,
                ),
            ),
        ),
        Step(
            "Do you have separate written permission for this act?",
            "§11.3(g)",
            675,
            679,
            (
                Choice(
                    "Every necessary rightsholder or a fully authorized representative granted it",
                    "Skip public return for that act only. Check every other act and version "
                    "separately.",
                    7,
                ),
                Choice(
                    "No, or I only have oral or incomplete permission",
                    "Use the ordinary public return rule. Maintaining the license text gives "
                    "no grant authority.",
                    4,
                ),
                Choice(
                    "The scope or authority is uncertain",
                    "Get review even if you already published. Check the ordinary route in "
                    "the meantime.",
                    4,
                ),
            ),
        ),
        Step(
            "Where can you publish the complete source?",
            "§§11.1, 11.3(b–c)",
            612,
            642,
            (
                Choice(
                    "A usable official repository or reporting location exists",
                    "Use a public fork of upstream with the exact base, a public pull request "
                    "preserving the full source or a reconstructable delta against an exact "
                    "commit, or an official public patch report with exact base, complete "
                    "diff and description. A qualifying fork needs no separate alert.",
                    5,
                ),
                Choice(
                    "Neither official route is usable",
                    "Publish the same complete material at another stable public location. "
                    "Convenience alone is insufficient.",
                    5,
                ),
                Choice(
                    "I cannot establish a usable route",
                    "Resolve the route before proceeding. A private upload or buyer-only "
                    "download cannot substitute for public access.",
                    5,
                ),
            ),
        ),
        Step(
            "Was the complete version public in time?",
            "§11.3(a–c)",
            597,
            642,
            (
                Choice(
                    f"Yes, {due} the first qualifying event date",
                    "Use calendar days at your principal place of business. A qualifying "
                    "repository public since development began can count.",
                    6,
                ),
                Choice(
                    "The first event is still ahead",
                    "Publish by that date in the time zone of your principal place of "
                    "business. Include build instructions, scripts, configuration and "
                    "dependency versions. Test reconstruction and public access.",
                    6,
                ),
                Choice(
                    "No, or the source was incomplete, gated or late",
                    "Pause affected acts. Correct the gap and check reinstatement. Later "
                    "publication does not erase a missed deadline.",
                    6,
                ),
            ),
        ),
        Step(
            "Does the complete source stay public?",
            "§11.3(d–f)",
            644,
            673,
            (
                Choice(
                    "Yes, or I am planning publication",
                    "Keep it readable without payment or login, cloneable and forkable where "
                    "supported. Before removing a fork, verify full merger or an "
                    "independently complete pull request. Keep unmerged changes public.",
                    7,
                ),
                Choice(
                    "An outside party took it down and no qualifying copy survives",
                    f"Republish the same material at another qualifying location within {days} "
                    "days of learning about the loss. If late, check breach and "
                    "reinstatement.",
                    7,
                ),
                Choice(
                    "I deliberately hid or deleted the only copy",
                    "There is no outage grace period. Restore access and review the breach. "
                    "Reopening the fork cannot erase the gap.",
                    7,
                ),
                Choice(
                    "Access failed or I cannot verify what happened",
                    "Check the history and surviving copies. One failed fetch does not "
                    "establish intentional withdrawal.",
                    7,
                ),
            ),
        ),
        Step(
            "Are you giving anyone copies?",
            "§§3.1–3.4, 11.3(h)",
            257,
            309,
            (
                Choice(
                    "I do not give anyone a copy",
                    "No recipient delivery step for this use. Keep any public posting duties "
                    "above.",
                    9,
                ),
                Choice(
                    "I give people source only",
                    "Pass on the complete license, identify the terms and tell recipients how "
                    "to get them. Preserve source rights and notices.",
                    8,
                ),
                Choice(
                    "I ship a binary, device or both source and binary",
                    "Give recipients timely, reasonable access to the covered source and "
                    "instructions to get it. Charge at most delivery cost. Preserve source "
                    "rights even under different binary terms. A public link alone is "
                    "insufficient without telling recipients.",
                    8,
                ),
                Choice(
                    "I am unsure whether a transfer counts",
                    "Review delivery separately, including contractor transfers and free copies.",
                    8,
                ),
            ),
        ),
        Step(
            "Which distribution terms apply?",
            "§§3, 11.6–11.7",
            712,
            748,
            (
                Choice(
                    "A recipient elects an eligible secondary license for a qualifying "
                    "combination without Exhibit B",
                    "For that recipient and copy, the elected license controls actual "
                    "conflicts. Keep notices as far as permitted. Prior breaches remain.",
                    9,
                ),
                Choice(
                    "Ordinary RC3 distribution, including a larger work",
                    "Include the full license and complete Exhibit C with source and "
                    "source-location mechanisms. Keep existing notices except necessary "
                    "factual corrections. Independent files can use other terms.",
                    9,
                ),
                Choice(
                    "I need another exception or extra terms",
                    "Keep ordinary delivery and Exhibit C duties unless an exception applies. "
                    "Get review. Offer support or warranties only on your own behalf. Do not "
                    "restrict recipients' source rights.",
                    9,
                ),
            ),
        ),
        Step(
            "Are you adopting RC3 for a project?",
            "§11.7 and Exhibits A–C",
            725,
            820,
            (
                Choice(
                    "I am adopting the draft",
                    "Confirm your authority. Specify the version and official locations, "
                    "preserve the generic Exhibit C and use Exhibit A or the permitted "
                    "identifier. Check Exhibit B before blocking secondary licensing.",
                    10,
                ),
                Choice(
                    "I am using an existing project",
                    "Check the version offered with your copy.",
                    10,
                ),
            ),
        ),
        Step(
            "Is an AI agent preparing changes?",
            "Exhibit C",
            787,
            820,
            (
                Choice(
                    "An agent is preparing changes",
                    "Reading alone adds no agent liability. Identify the base, preserve "
                    "notices, prepare the patch and warn before monetization. Confirm "
                    "permission before posting. Withhold secrets and unrelated code. Escalate "
                    "conflicts.",
                    11,
                ),
                Choice("No agent is involved", "Keep the obligations already identified.", 11),
            ),
        ),
        Step(
            "Is there a breach, dispute or other obstacle?",
            "§§4–5",
            326,
            371,
            (
                Choice(
                    "I missed a condition",
                    "Stop relying on affected rights. Check each contributor. First "
                    "non-willful breaches allow provisional reinstatement on compliance. "
                    f"Check the {rules['notice']}-day notice and {rules['cure']}-day cure "
                    "rules. Repeat violations after notice or willful violations require "
                    "express written reinstatement.",
                    None,
                ),
                Choice(
                    "A law, court order, patent claim or dispute is involved",
                    "Get review. Comply as far as possible and document legally blocked terms "
                    "as required. A private NDA alone does not qualify. Patent litigation can "
                    "affect grants.",
                    None,
                ),
                Choice(
                    "No known obstacle",
                    "Follow every applicable step above. Recheck when the version, use, "
                    "recipient or public access changes.",
                    None,
                ),
            ),
        ),
    ]


NOTES = (
    "Public means stable access without payment, login or approval. Include everything needed "
    "to rebuild the covered part, including scripts, configuration and dependency versions. "
    "Separate private material and secrets without removing required covered code. "
    "If that is impossible, stop and seek review before posting.",
    "Check the actual grant and version. Earlier licenses remain in place. RC3 does not "
    "give blanket patent or trademark rights. Read §§6–10 for warranty exclusions, liability, "
    "disputes and version choices.",
)


def markdown(tree: list[Step]) -> str:
    lines = [
        "# RC3 in three seconds",
        "\n".join(f"- **{label}** {action}" for label, action in HEADLINE),
        SCOPE,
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
        lines.append(f"[{step.section}](LICENSE#L{step.start}-L{step.end})")
    lines.extend(
        [
            "## What to include and what to check",
            *NOTES,
            "[Full draft](LICENSE) · [Clause coverage](COVERAGE.md) · "
            "[Interactive guide](DECISION.html) · Download the HTML file and open it locally.",
        ]
    )
    return "\n\n".join(lines) + "\n"


def interactive(tree: list[Step]) -> str:
    template = Path("formal/book/guide.html").read_text(encoding="utf8")
    data = json.dumps([asdict(step) for step in tree], ensure_ascii=False).replace("<", r"\u003c")
    return (
        template.replace("@@STEPS@@", data)
        .replace(
            "@@HEADLINE@@",
            "".join(f"<div><b>{label}</b> {action}</div>" for label, action in HEADLINE),
        )
        .replace("@@SCOPE@@", SCOPE)
        .replace("@@NOTES@@", "</p><p>".join(NOTES))
    )
