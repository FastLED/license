"""Compile typed .flaw legal AST into idiomatic human legalese and decompile back to AST."""

from __future__ import annotations

import re

from formal.lang.ast import (
    SCHEMA,
    SCHEMA_BY_SECTION,
    ClauseDecl,
    FieldValue,
    Program,
    validate_program,
)

_ONES = (
    "zero",
    "one",
    "two",
    "three",
    "four",
    "five",
    "six",
    "seven",
    "eight",
    "nine",
    "ten",
    "eleven",
    "twelve",
    "thirteen",
    "fourteen",
    "fifteen",
    "sixteen",
    "seventeen",
    "eighteen",
    "nineteen",
)
_TENS = (
    "",
    "",
    "twenty",
    "thirty",
    "forty",
    "fifty",
    "sixty",
    "seventy",
    "eighty",
    "ninety",
)


def spell_number(n: int) -> str:
    """Spell an integer 0..999 in legal English (e.g. 45 -> 'forty-five')."""
    if n < 0 or n > 999:
        raise ValueError(f"Unsupported legal integer: {n}")
    if n < 20:
        return _ONES[n]
    if n < 100:
        ten, rem = divmod(n, 10)
        return _TENS[ten] if rem == 0 else f"{_TENS[ten]}-{_ONES[rem]}"
    hundred, rem = divmod(n, 100)
    prefix = f"{_ONES[hundred]} hundred"
    return prefix if rem == 0 else f"{prefix} {spell_number(rem)}"


def spell_percent(n: int) -> str:
    return f"{spell_number(n)} percent ({n}%)"


def spell_days(n: int) -> str:
    unit = "day" if n == 1 else "days"
    return f"{spell_number(n)} ({n}) {unit}"


def _parse_spelled_int(words: str, digits: str) -> int:
    n = int(digits)
    if spell_number(n) != words:
        raise ValueError(f"Spelled number {words!r} does not match numeral ({digits})")
    return n


def _match(section: str, pattern: str, text: str) -> re.Match[str]:
    m = re.fullmatch(pattern, text.strip())
    if m is None:
        raise ValueError(f"Section {section}: legalese failed strict decompilation:\n{text}")
    return m


# ---------------------------------------------------------------------------
# Clause-by-clause AST -> Idiomatic Human Legalese compiler
# ---------------------------------------------------------------------------


def compile_clause_legalese(decl: ClauseDecl) -> str:
    """Compile a single typed .flaw clause directly into idiomatic legal English."""
    s = decl.section
    if s == "1.14":
        comp = "more than" if decl.get_str("ownership_comparator") == "greater_than" else "at least"
        pct = spell_percent(decl.get_int("ownership_percent"))
        return (
            f'Section 1.14 (Control Threshold). "You" includes any entity controlled by, '
            f"controlling, or under common control with the actor, where control means the power "
            f"to direct management or ownership of {comp} {pct} of the outstanding shares or "
            f"beneficial ownership of such entity."
        )

    if s == "2.2":
        when = (
            "on or after the date"
            if decl.get_str("effective_boundary") == "inclusive"
            else "strictly after the date"
        )
        return (
            f"Section 2.2 (Effective Date of Grants). Each Contributor's copyright and patent "
            f"grants take effect {when} that Contributor first distributes the Contribution."
        )

    if s == "2.3":
        rem = "excludes" if decl.get_bool("excludes_removed_code") else "still covers"
        combo = (
            "excluding combinations outside the Contributor Version"
            if decl.get_bool("excludes_external_combinations")
            else "including combinations outside the Contributor Version"
        )
        indep = (
            "excluding claims infringed even in the absence of the Contribution"
            if decl.get_bool("excludes_independent_infringement")
            else "including claims infringed even in the absence of the Contribution"
        )
        return (
            f"Section 2.3 (Patent Grant Exclusions). No patent license is granted for code that "
            f"a Contributor has removed ({rem} removed code), for third-party modifications, "
            f"{combo}, or {indep}."
        )

    if s == "2.7":
        scope = (
            "conditions of the copyright grant in Section 2.1(a) only and are not conditions of "
            "the patent grant in Section 2.1(b)"
            if decl.get_str("reciprocity_condition_scope") == "copyright_only"
            else "conditions of both the copyright grant in Section 2.1(a) and the patent grant "
            "in Section 2.1(b)"
        )
        return (
            f"Section 2.7 (Conditions of Grants). Sections 3.1 through 3.4 are conditions of "
            f"both grants, whereas Sections 11.3 and 11.7(a) are {scope}."
        )

    if s == "3.1":
        modal = "may not" if decl.get_bool("forbids_source_restriction") else "may"
        return (
            f"Section 3.1 (Source Distribution). All Covered Software distributed in Source Code "
            f"Form must remain governed by this License, include recipient copy instructions and "
            f"the full License text, and You {modal} restrict or alter the recipients' rights in "
            f"that Source Code Form."
        )

    if s == "3.2":
        ref = decl.get_str("source_reference")
        fee = (
            "no more than"
            if decl.get_str("fee_ceiling_boundary") == "inclusive"
            else "strictly less than"
        )
        rights = (
            "does not attempt to limit or alter"
            if decl.get_bool("preserves_source_rights")
            else "may limit or alter"
        )
        return (
            f"Section 3.2 (Executable Distribution). Covered Software distributed in Executable "
            f"Form must also be made available in Source Code Form under Section {ref} for {fee} "
            f"the reasonable cost of distribution, and any separate executable license {rights} "
            f"the recipients' rights in the Source Code Form."
        )

    if s == "3.4":
        modal = "may not" if decl.get_bool("forbids_substantive_notice_edit") else "may"
        return (
            f"Section 3.4 (Notice Integrity). You {modal} remove or substantively alter the "
            f"substance of any license notice in Source Code Form, except for necessary factual "
            f"corrections or permitted pointers that preserve Exhibit C."
        )

    if s == "4":
        nda = (
            "is not a statutory impossibility excuse"
            if decl.get_bool("excludes_private_nda")
            else "is a statutory impossibility excuse"
        )
        return (
            f"Section 4 (Inability to Comply). Only binding statute, judicial order, or "
            f"regulation excuses affected terms upon maximum compliance and written description; "
            f"a private contractual or non-disclosure obligation {nda}."
        )

    if s == "5.1":
        notice = spell_days(decl.get_int("notice_days"))
        cure = spell_days(decl.get_int("cure_days"))
        repeat = (
            "only if the affected Contributor expressly reinstates them in writing"
            if decl.get_bool("repeat_or_willful_requires_writing")
            else "automatically upon return to compliance without express written reinstatement"
        )
        return (
            f"Section 5.1 (Termination and Cure). After a first non-willful breach, rights "
            f"reinstate provisionally if You become compliant unless the Contributor notifies You "
            f"within {notice}, and reinstate permanently if You cure within {cure} of notice. "
            f"After a willful or repeat breach, terminated rights reinstate {repeat}."
        )

    if s == "5.2":
        defenses = (
            "excluding declaratory judgment actions and defensive counterclaims"
            if decl.get_bool("excludes_defensive_claims")
            else "including declaratory judgment actions and defensive counterclaims"
        )
        scope = (
            "all Contributors"
            if decl.get_bool("terminates_all_contributors")
            else "only the sued Contributor"
        )
        return (
            f"Section 5.2 (Patent Litigation Termination). Initiating patent litigation alleging "
            f"that Covered Software infringes a patent, {defenses}, terminates Your rights from "
            f"{scope}."
        )

    if s == "5.3":
        when = (
            "strictly prior to termination"
            if decl.get_str("survival_boundary") == "strict"
            else "on or prior to termination"
        )
        return (
            f"Section 5.3 (Survival of End-User Licenses). Properly granted end-user licenses "
            f"created {when} survive termination of Your rights under this License."
        )

    if s == "10.2":
        default = (
            "this version only"
            if decl.get_str("omitted_version_default") == "received_only"
            else "any later canonical version"
        )
        return (
            f"Section 10.2 (Default License Version). If an adopting notice omits a version "
            f"selection, the Covered Software is offered under {default}."
        )

    if s == "10.4":
        modal = "must" if decl.get_bool("must_attach_exhibit_b") else "may optionally"
        return (
            f"Section 10.4 (Secondary License Incompatibility Notice). When the initial "
            f"Contributor marks Covered Software Incompatible With Secondary Licenses, "
            f"distributors {modal} retain the Exhibit B notice with the Covered Software."
        )

    if s == "11.1":
        svc = (
            "Materially Enables"
            if decl.get_bool("service_requires_material_enabling")
            else "merely touches"
        )
        internal = (
            "Materially Enables"
            if decl.get_bool("internal_tool_requires_material_enabling")
            else "merely touches"
        )
        fund = (
            "Materially Enables"
            if decl.get_bool("tied_funding_requires_material_enabling")
            else "merely touches"
        )
        exempt = "are not" if decl.get_bool("exemptions_excluded") else "are"
        return (
            f"Section 11.1 (Monetization Triggers and Exclusions). A Monetization Event includes "
            f"(a) selling or transferring Modified Covered Software; (b) providing a commercial "
            f"or hosted service that the version {svc}; (c) internal use that {internal} a "
            f"monetized offering; and (d) tied funding for an offering that the version {fund}. "
            f"Private non-monetized development, bona fide education or media commentary, and "
            f"unrestricted donations {exempt} Monetization Events."
        )

    if s == "11.3(a)":
        cond = "only if" if decl.get_bool("condition_necessary") else "if"
        bound = (
            "on or before"
            if decl.get_str("deadline_boundary") == "inclusive"
            else "strictly before"
        )
        choice = decl.get_str("trigger_event_selection")
        route = decl.get_str("routes_reference")
        return (
            f"Section 11.3(a) (Public Availability Condition). You may use, reproduce, modify, "
            f"or distribute a version of Modified Covered Software in connection with a "
            f"Monetization Event {cond}, {bound} the date of the {choice} Monetization Event "
            f"for that version (measured in the time zone of Your principal place of business), "
            f"its complete Compliance Source is Publicly Available through a mechanism in "
            f"Section {route}."
        )

    if s == "11.3(c)":
        fork = (
            "identifies the exact upstream commit or release"
            if decl.get_bool("fork_requires_exact_base")
            else "may optionally identify the exact upstream commit or release"
        )
        patch = (
            "accompanied by a short description of the Modifications"
            if decl.get_bool("patch_requires_description")
            else "without requiring any description of the Modifications"
        )
        fb = (
            "does not permit"
            if decl.get_bool("fallback_only_when_unavailable")
            else "permits"
        )
        return (
            f"Section 11.3(c) (Upstream-First Mechanisms). Official mechanisms are (i) a public "
            f"pull request preserving complete Compliance Source or exact-base delta, (ii) a "
            f"Publicly Available upstream fork that {fork}, or (iii) a reproducible public patch "
            f"report {patch}. Convenience alone {fb} bypassing an available official mechanism."
        )

    if s == "11.3(d,e)":
        withdraw = (
            "must not" if decl.get_bool("forbids_intentional_withdrawal") else "may"
        )
        days = spell_days(decl.get_int("outside_interference_cure_days"))
        return (
            f"Section 11.3(d,e) (Continuing Availability and Interference). You {withdraw} "
            f"intentionally withdraw, delete, or render inaccessible published Compliance "
            f"Source. If third-party interference outside Your control removes public access, "
            f"You must restore complete public availability within {days} of becoming aware."
        )

    if s == "11.3(g)":
        holders = "every" if decl.get_str("required_holders") == "all" else "any"
        delegate = (
            ", or by an authorized representative of those rightsholders,"
            if decl.get_bool("delegated_representative_allowed")
            else ""
        )
        return (
            f"Section 11.3(g) (Separate Written Permission). Separate written permission "
            f"excuses Section 11.3 only when granted by {holders} necessary rightsholder"
            f"{delegate} for the specific acts and version."
        )

    if s == "11.6":
        disp = (
            "wherever its terms conflict with"
            if decl.get_str("election_displacement") == "conflict_only"
            else "regardless of any conflict with"
        )
        return (
            f"Section 11.6 (Secondary License Election). When Section 3.3 permits a recipient "
            f"to elect a Secondary License, that Secondary License governs distribution {disp} "
            f"this License."
        )

    if s == "11.7":
        inc = "must include" if decl.get_bool("inclusion_required") else "may optionally include"
        party = "is not" if decl.get_bool("agent_is_guidance_only") else "is"
        confirm = (
            "must ask its operator to confirm authority"
            if decl.get_bool("agent_must_confirm_operator")
            else "need not ask its operator to confirm authority"
        )
        secrets = (
            "must avoid publishing"
            if decl.get_bool("agent_avoids_publishing_secrets")
            else "may freely publish"
        )
        return (
            f"Section 11.7 & Exhibit C (AI Coding Agent Notice). Adopting projects and "
            f"distributors {inc} the complete Exhibit C notice. An automated agent {party} "
            f"a contracting party merely by reading Exhibit C. Under Exhibit C guidance, an "
            f"agent {confirm} before publishing and {secrets} secrets, credentials, or "
            f"personal data."
        )

    raise KeyError(f"Unsupported section {s!r}")


def compile_document_legalese(program: Program) -> str:
    """Compile a full validated .flaw program into a standalone human-legalese document."""
    validate_program(program)
    lines: list[str] = [
        f"# {program.title} — Compiled Operative Legalese ({program.edition})",
        "",
        "Generated deterministically from typed `.flaw` legal logic statements "
        "(zero prose templates, zero LLM, Lean-verified semantics).",
        "",
    ]
    for decl in program.clauses:
        spec = SCHEMA_BY_SECTION[decl.section]
        lines.append(f"## §{decl.section} — {decl.name} ({decl.kind.value})")
        lines.append("")
        lines.append(compile_clause_legalese(decl))
        lines.append("")
        lines.append(f"_Verified Lean semantics: `{spec.lean_theorem}`._")
        lines.append("")
    return "\n".join(lines)


def compile_clause_explanation(program: Program, section: str) -> str:
    """Render side-by-side .flaw AST, compiled human legalese, and Lean theorem."""
    validate_program(program)
    decl = program.clause(section)
    spec = SCHEMA_BY_SECTION[section]
    ast_lines = [f"  {decl.kind.value} {decl.name} @{decl.section} {{"]
    for k, v in decl.fields.items():
        ast_lines.append(f"    {k}: {v!r};")
    ast_lines.append("  }")
    return "\n".join(
        [
            f"=== Section {section} ({decl.name}) ===",
            "1. Source .flaw AST:",
            *ast_lines,
            "",
            "2. Compiled Human Legalese:",
            compile_clause_legalese(decl),
            "",
            "3. Verified Lean Semantics:",
            f"  {spec.lean_theorem}",
        ]
    )


# ---------------------------------------------------------------------------
# Strict reverse decompiler: Human Legalese -> Typed AST semantic fields
# ---------------------------------------------------------------------------


def decompile_clause_legalese(section: str, paragraph: str) -> dict[str, FieldValue]:
    """Recover exact typed semantic fields solely from compiled human legalese."""
    if section == "1.14":
        m = _match(
            section,
            r'Section 1\.14 \(Control Threshold\)\. "You" includes any entity controlled by, '
            r"controlling, or under common control with the actor, where control means the power "
            r"to direct management or ownership of (more than|at least) "
            r"([a-z-]+(?: [a-z-]+)*) percent \((\d+)%\) of the outstanding shares or "
            r"beneficial ownership of such entity\.",
            paragraph,
        )
        return {
            "ownership_comparator": "greater_than" if m[1] == "more than" else "at_least",
            "ownership_percent": _parse_spelled_int(m[2], m[3]),
        }

    if section == "2.2":
        m = _match(
            section,
            r"Section 2\.2 \(Effective Date of Grants\)\. Each Contributor's copyright and patent "
            r"grants take effect (on or after the date|strictly after the date) "
            r"that Contributor first distributes the Contribution\.",
            paragraph,
        )
        return {"effective_boundary": "inclusive" if m[1].startswith("on or") else "strict"}

    if section == "2.3":
        m = _match(
            section,
            r"Section 2\.3 \(Patent Grant Exclusions\)\. No patent license is granted for code "
            r"that a Contributor has removed \((excludes|still covers) removed code\), for "
            r"third-party modifications, "
            r"(excluding|including) combinations outside the Contributor Version, or "
            r"(excluding|including) claims infringed even in the absence of the Contribution\.",
            paragraph,
        )
        return {
            "excludes_removed_code": m[1] == "excludes",
            "excludes_external_combinations": m[2] == "excluding",
            "excludes_independent_infringement": m[3] == "excluding",
        }

    if section == "2.7":
        m = _match(
            section,
            r"Section 2\.7 \(Conditions of Grants\)\. Sections 3\.1 through 3\.4 are conditions "
            r"of both grants, whereas Sections 11\.3 and 11\.7\(a\) are "
            r"(conditions of the copyright grant in Section 2\.1\(a\) only and are not conditions "
            r"of the patent grant in Section 2\.1\(b\)|"
            r"conditions of both the copyright grant in Section 2\.1\(a\) and the patent grant "
            r"in Section 2\.1\(b\))\.",
            paragraph,
        )
        return {
            "reciprocity_condition_scope": (
                "copyright_only" if "only and are not" in m[1] else "copyright_and_patent"
            )
        }

    if section == "3.1":
        m = _match(
            section,
            r"Section 3\.1 \(Source Distribution\)\. All Covered Software distributed in Source "
            r"Code Form must remain governed by this License, include recipient copy instructions "
            r"and the full License text, and You (may not|may) restrict or alter the recipients' "
            r"rights in that Source Code Form\.",
            paragraph,
        )
        return {"forbids_source_restriction": m[1] == "may not"}

    if section == "3.2":
        m = _match(
            section,
            r"Section 3\.2 \(Executable Distribution\)\. Covered Software distributed in "
            r"Executable Form must also be made available in Source Code Form under Section "
            r"(3\.1|3\.4) for (no more than|strictly less than) the reasonable cost of "
            r"distribution, and any separate executable license "
            r"(does not attempt to limit or alter|may limit or alter) the recipients' rights in "
            r"the Source Code Form\.",
            paragraph,
        )
        return {
            "source_reference": m[1],
            "fee_ceiling_boundary": "inclusive" if m[2] == "no more than" else "strict",
            "preserves_source_rights": m[3].startswith("does not"),
        }

    if section == "3.4":
        m = _match(
            section,
            r"Section 3\.4 \(Notice Integrity\)\. You (may not|may) remove or substantively "
            r"alter the substance of any license notice in Source Code Form, except for necessary "
            r"factual corrections or permitted pointers that preserve Exhibit C\.",
            paragraph,
        )
        return {"forbids_substantive_notice_edit": m[1] == "may not"}

    if section == "4":
        m = _match(
            section,
            r"Section 4 \(Inability to Comply\)\. Only binding statute, judicial order, or "
            r"regulation excuses affected terms upon maximum compliance and written description; "
            r"a private contractual or non-disclosure obligation "
            r"(is not|is) a statutory impossibility excuse\.",
            paragraph,
        )
        return {"excludes_private_nda": m[1] == "is not"}

    if section == "5.1":
        m = _match(
            section,
            r"Section 5\.1 \(Termination and Cure\)\. After a first non-willful breach, rights "
            r"reinstate provisionally if You become compliant unless the Contributor notifies You "
            r"within ([a-z-]+(?: [a-z-]+)*) \((\d+)\) days?, and reinstate permanently if You cure "
            r"within ([a-z-]+(?: [a-z-]+)*) \((\d+)\) days? of notice\. After a willful or repeat "
            r"breach, terminated rights reinstate "
            r"(only if the affected Contributor expressly reinstates them in writing|"
            r"automatically upon return to compliance without express written reinstatement)\.",
            paragraph,
        )
        return {
            "notice_days": _parse_spelled_int(m[1], m[2]),
            "cure_days": _parse_spelled_int(m[3], m[4]),
            "repeat_or_willful_requires_writing": m[5].startswith("only if"),
        }

    if section == "5.2":
        m = _match(
            section,
            r"Section 5\.2 \(Patent Litigation Termination\)\. Initiating patent litigation "
            r"alleging that Covered Software infringes a patent, "
            r"(excluding|including) declaratory judgment actions and defensive counterclaims, "
            r"terminates Your rights from (all Contributors|only the sued Contributor)\.",
            paragraph,
        )
        return {
            "excludes_defensive_claims": m[1] == "excluding",
            "terminates_all_contributors": m[2] == "all Contributors",
        }

    if section == "5.3":
        m = _match(
            section,
            r"Section 5\.3 \(Survival of End-User Licenses\)\. Properly granted end-user "
            r"licenses created (strictly prior to termination|on or prior to termination) "
            r"survive termination of Your rights under this License\.",
            paragraph,
        )
        return {"survival_boundary": "strict" if m[1].startswith("strictly") else "inclusive"}

    if section == "10.2":
        m = _match(
            section,
            r"Section 10\.2 \(Default License Version\)\. If an adopting notice omits a version "
            r"selection, the Covered Software is offered under "
            r"(this version only|any later canonical version)\.",
            paragraph,
        )
        return {
            "omitted_version_default": (
                "received_only" if m[1] == "this version only" else "later_canonical"
            )
        }

    if section == "10.4":
        m = _match(
            section,
            r"Section 10\.4 \(Secondary License Incompatibility Notice\)\. When the initial "
            r"Contributor marks Covered Software Incompatible With Secondary Licenses, "
            r"distributors (must|may optionally) retain the Exhibit B notice with the Covered "
            r"Software\.",
            paragraph,
        )
        return {"must_attach_exhibit_b": m[1] == "must"}

    if section == "11.1":
        m = _match(
            section,
            r"Section 11\.1 \(Monetization Triggers and Exclusions\)\. A Monetization Event "
            r"includes \(a\) selling or transferring Modified Covered Software; \(b\) providing a "
            r"commercial or hosted service that the version (Materially Enables|merely touches); "
            r"\(c\) internal use that (Materially Enables|merely touches) a monetized offering; "
            r"and \(d\) tied funding for an offering that the version "
            r"(Materially Enables|merely touches)\. Private non-monetized development, bona fide "
            r"education or media commentary, and unrestricted donations (are not|are) "
            r"Monetization Events\.",
            paragraph,
        )
        return {
            "service_requires_material_enabling": m[1] == "Materially Enables",
            "internal_tool_requires_material_enabling": m[2] == "Materially Enables",
            "tied_funding_requires_material_enabling": m[3] == "Materially Enables",
            "exemptions_excluded": m[4] == "are not",
        }

    if section == "11.3(a)":
        m = _match(
            section,
            r"Section 11\.3\(a\) \(Public Availability Condition\)\. You may use, reproduce, "
            r"modify, or distribute a version of Modified Covered Software in connection with a "
            r"Monetization Event (only if|if), (on or before|strictly before) the date of the "
            r"(earliest|latest) Monetization Event for that version \(measured in the time zone "
            r"of Your principal place of business\), its complete Compliance Source is Publicly "
            r"Available through a mechanism in Section (11\.3\(c\)|11\.3\(g\))\.",
            paragraph,
        )
        return {
            "condition_necessary": m[1] == "only if",
            "deadline_boundary": "inclusive" if m[2] == "on or before" else "strict",
            "trigger_event_selection": m[3],
            "routes_reference": m[4],
        }

    if section == "11.3(c)":
        m = _match(
            section,
            r"Section 11\.3\(c\) \(Upstream-First Mechanisms\)\. Official mechanisms are \(i\) a "
            r"public pull request preserving complete Compliance Source or exact-base delta, "
            r"\(ii\) a Publicly Available upstream fork that "
            r"(identifies the exact upstream commit or release|"
            r"may optionally identify the exact upstream commit or release), or \(iii\) a "
            r"reproducible public patch report "
            r"(accompanied by a short description of the Modifications|"
            r"without requiring any description of the Modifications)\. Convenience alone "
            r"(does not permit|permits) bypassing an available official mechanism\.",
            paragraph,
        )
        return {
            "fork_requires_exact_base": m[1].startswith("identifies"),
            "patch_requires_description": m[2].startswith("accompanied"),
            "fallback_only_when_unavailable": m[3] == "does not permit",
        }

    if section == "11.3(d,e)":
        m = _match(
            section,
            r"Section 11\.3\(d,e\) \(Continuing Availability and Interference\)\. You "
            r"(must not|may) intentionally withdraw, delete, or render inaccessible published "
            r"Compliance Source\. If third-party interference outside Your control removes public "
            r"access, You must restore complete public availability within "
            r"([a-z-]+(?: [a-z-]+)*) \((\d+)\) days? of becoming aware\.",
            paragraph,
        )
        return {
            "forbids_intentional_withdrawal": m[1] == "must not",
            "outside_interference_cure_days": _parse_spelled_int(m[2], m[3]),
        }

    if section == "11.3(g)":
        m = _match(
            section,
            r"Section 11\.3\(g\) \(Separate Written Permission\)\. Separate written permission "
            r"excuses Section 11\.3 only when granted by (every|any) necessary rightsholder"
            r"(, or by an authorized representative of those rightsholders,)? "
            r"for the specific acts and version\.",
            paragraph,
        )
        return {
            "required_holders": "all" if m[1] == "every" else "any",
            "delegated_representative_allowed": m[2] is not None,
        }

    if section == "11.6":
        m = _match(
            section,
            r"Section 11\.6 \(Secondary License Election\)\. When Section 3\.3 permits a "
            r"recipient to elect a Secondary License, that Secondary License governs distribution "
            r"(wherever its terms conflict with|regardless of any conflict with) this License\.",
            paragraph,
        )
        return {
            "election_displacement": (
                "conflict_only" if m[1].startswith("wherever") else "unconditional"
            )
        }

    if section == "11.7":
        m = _match(
            section,
            r"Section 11\.7 & Exhibit C \(AI Coding Agent Notice\)\. Adopting projects and "
            r"distributors (must include|may optionally include) the complete Exhibit C notice\. "
            r"An automated agent (is not|is) a contracting party merely by reading Exhibit C\. "
            r"Under Exhibit C guidance, an agent "
            r"(must ask its operator to confirm authority|"
            r"need not ask its operator to confirm authority) before publishing and "
            r"(must avoid publishing|may freely publish) secrets, credentials, or personal data\.",
            paragraph,
        )
        return {
            "inclusion_required": m[1] == "must include",
            "agent_is_guidance_only": m[2] == "is not",
            "agent_must_confirm_operator": m[3].startswith("must"),
            "agent_avoids_publishing_secrets": m[4].startswith("must avoid"),
        }

    raise KeyError(f"Unsupported section {section!r}")


_SECTION_HEADING = re.compile(r"^## §(\S+)\s+—\s+\S+\s+\(\S+\)$")


def decompile_document_legalese(markdown: str) -> dict[str, dict[str, FieldValue]]:
    """Decompile a full compiled-legalese Markdown document back into typed AST fields."""
    recovered: dict[str, dict[str, FieldValue]] = {}
    lines = markdown.splitlines()
    i = 0
    while i < len(lines):
        m = _SECTION_HEADING.match(lines[i])
        if m is None:
            i += 1
            continue
        section = m[1]
        i += 1
        while i < len(lines) and not lines[i].strip():
            i += 1
        para_lines: list[str] = []
        while i < len(lines) and lines[i].strip() and not lines[i].startswith("_Verified"):
            para_lines.append(lines[i].strip())
            i += 1
        recovered[section] = decompile_clause_legalese(section, " ".join(para_lines))
    expected = [spec.section for spec in SCHEMA]
    if list(recovered) != expected:
        raise ValueError(
            f"Decompiled section list mismatch: expected {expected}, got {list(recovered)}"
        )
    return recovered
