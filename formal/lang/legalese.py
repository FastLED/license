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


def compile_clause_legalese(decl: ClauseDecl, *, edition: str = "rc3") -> str:
    """Compile a single typed .flaw clause directly into idiomatic legal English."""
    s = decl.section
    is_rc4 = edition != "rc3"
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
            "on the date"
            if decl.get_str("effective_boundary") == "inclusive"
            else "strictly after the date"
        )
        return (
            f"Section 2.2 (Effective Date of Grants). Each Contributor's copyright and patent "
            f"grants take effect {when} that Contributor first distributes such Contribution."
        )

    if s == "2.3":
        rem = (
            "for code that a Contributor has removed from Covered Software"
            if decl.get_bool("excludes_removed_code")
            else "(while still covering code that a Contributor has removed from Covered Software)"
        )
        combo = (
            "or by combinations of its Contributions with other software outside its "
            "Contributor Version"
            if decl.get_bool("excludes_external_combinations")
            else "(while still covering combinations of its Contributions with other software "
            "outside its Contributor Version)"
        )
        indep = (
            "or under Patent Claims infringed by Covered Software in the absence of its "
            "Contributions"
            if decl.get_bool("excludes_independent_infringement")
            else "(while still covering Patent Claims infringed by Covered Software in the "
            "absence of its Contributions)"
        )
        return (
            f"Section 2.3 (Patent Grant Exclusions). No patent license is granted {rem}, for "
            f"infringements caused by Your and any other third party's modifications of Covered "
            f"Software {combo}, {indep}."
        )

    if s == "2.7":
        scope = (
            "conditions of the copyright grant in Section 2.1(a) only and are not conditions of "
            "the patent grant in Section 2.1(b)"
            if decl.get_str("reciprocity_condition_scope") == "copyright_only"
            else "conditions of both the copyright grant in Section 2.1(a) and the patent grant "
            "in Section 2.1(b)"
        )
        firewall = (
            " For clarity, a failure to comply solely with Section 11.3, Section 11.7(a), or "
            "both does not condition or terminate the patent license in Section 2.1(b), even if "
            "that failure also implicates Sections 3.1, 3.2, 3.3, or 3.4."
            if is_rc4 and decl.get_str("reciprocity_condition_scope") == "copyright_only"
            else ""
        )
        return (
            f"Section 2.7 (Conditions of Grants). Sections 3.1 through 3.4 are conditions of "
            f"both grants, whereas Sections 11.3 and 11.7(a) are {scope}.{firewall}"
        )

    if s == "3.1":
        modal = "may not" if decl.get_bool("forbids_source_restriction") else "may"
        return (
            f"Section 3.1 (Source Distribution). All Covered Software distributed in Source Code "
            f"Form must remain governed by this License, inform recipients how to obtain a copy "
            f"and include the full License text, and You {modal} restrict or alter the "
            f"recipients' rights in that Source Code Form."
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
            f"Form must also be made available in Source Code Form under Section {ref}, informing "
            f"recipients how to obtain it in a timely manner by reasonable means for {fee} the "
            f"cost of distribution, provided that any separate executable license {rights} the "
            f"recipients' rights in the Source Code Form."
        )

    if s == "3.4":
        modal = "may not" if decl.get_bool("forbids_substantive_notice_edit") else "may"
        return (
            f"Section 3.4 (Notice Integrity). You {modal} remove or alter the substance of any "
            f"license notice in Source Code Form, except for necessary factual corrections, or "
            f"relocating or removing a source-file pointer to the AI Coding Agent Notice while "
            f"keeping the complete notice required by Section 11.7(a) included."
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
        if decl.get_bool("repeat_or_willful_requires_writing"):
            return (
                f"Section 5.1 (Termination and Cure). For a first, non-willful breach with "
                f"respect to a particular Contributor, Your rights from that Contributor "
                f"reinstate provisionally when You become compliant. That reinstatement becomes "
                f"ongoing if (a) the Contributor does not notify You within {notice} after You "
                f"become compliant, or (b) the Contributor notifies You and You become compliant "
                f"within {cure} after receiving the notice. Reinstatement is prospective only "
                f"and does not release claims for earlier unlicensed acts. After a willful or "
                f"repeat breach following notice, terminated rights reinstate only if the "
                f"affected Contributor expressly reinstates them in writing."
            )
        return (
            f"Section 5.1 (Termination and Cure). Rights conditioned on a term (as stated in "
            f"Section 2.7) terminate automatically upon non-compliance and reinstate "
            f"provisionally with respect to a particular Contributor when You become compliant "
            f"with that term. If You have not previously received notice of non-compliance from "
            f"that Contributor, that reinstatement becomes ongoing (and cannot be defeated by "
            f"written final termination) if (a) that Contributor does not notify You of the "
            f"non-compliance prior to {notice} after compliance, or (b) You are already "
            f"compliant when that first notice arrives or become compliant within {cure} after "
            f"receiving it. For a repeat violation after prior notice or a late cure, "
            f"provisional reinstatement converts to ongoing {notice} after You both become "
            f"compliant and notify that Contributor in writing of compliance, unless that "
            f"Contributor explicitly and finally terminates those rights in writing (whether "
            f"before or within that sixty-day period), in which case they remain terminated "
            f"unless expressly reinstated in writing. Reinstatement is prospective only and does "
            f"not release claims for earlier unlicensed acts."
        )

    if s == "5.2":
        defenses = (
            "excluding declaratory judgment actions, counter-claims, and cross-claims"
            if decl.get_bool("excludes_defensive_claims")
            else "including declaratory judgment actions, counter-claims, and cross-claims"
        )
        scope = (
            "any and all Contributors"
            if decl.get_bool("terminates_all_contributors")
            else "only the sued Contributor"
        )
        return (
            f"Section 5.2 (Patent Litigation Termination). Initiating patent litigation alleging "
            f"that a Contributor Version directly or indirectly infringes any patent "
            f"({defenses}) terminates Your rights from {scope}."
        )

    if s == "5.3":
        when = (
            "strictly prior to termination"
            if decl.get_str("survival_boundary") == "strict"
            else "on or prior to termination"
        )
        return (
            f"Section 5.3 (Survival of End-User Licenses). End-user license agreements "
            f"(excluding distributors and resellers) validly granted by You or Your distributors "
            f"{when} survive termination of Your rights under this License."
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
            f"Section 11.1 (Monetization Triggers and Exclusions). A Monetization Event occurs "
            f"when You (or a person acting under Your authority) receive or become entitled to "
            f"consideration involving a version of Modified Covered Software that You created, "
            f"commissioned, or control through: (a) selling or transferring it or a product "
            f"embodying it; (b) providing a commercial or hosted service that the version {svc}; "
            f"(c) internal use that {internal} a monetized offering; or (d) tied funding for an "
            f"offering that the version {fund}. Private non-monetized development, bona fide "
            f"education or media commentary (provided it does not sell or provide for "
            f"consideration usable Modified Covered Software, access to it, or a commercial "
            f"product, service, or deliverable it Materially Enables), and unrestricted "
            f"donations {exempt} Monetization Events; intra-group, exclusive-contractor, and "
            f"passive-reseller rules apply separately."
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
        tz = (
            "the acting entity's principal place of business "
            "(or residence for an individual, or UTC if none)"
            if is_rc4
            else "Your principal place of business"
        )
        preorder = (
            " Where consideration or tied funding is received or becomes due before a version "
            "exists or is placed into monetized use, its deadline is no later than the date it "
            "is first deployed, distributed, or used to develop, fulfill, or operate the "
            "monetized offering."
            if is_rc4
            else ""
        )
        return (
            f"Section 11.3(a) (Public Availability Condition). You may use, reproduce, modify, "
            f"or distribute a version of Modified Covered Software in connection with a "
            f"Monetization Event {cond}, {bound} the date of the {choice} Monetization Event "
            f"for that version (measured in the time zone of {tz}), "
            f"its complete Compliance Source is Publicly Available through a mechanism in "
            f"Section {route}.{preorder}"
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
        if is_rc4:
            return (
                f"Section 11.3(c) (Upstream-First Mechanisms). Official mechanisms are (i) a "
                f"public pull request independently preserving complete Compliance Source or "
                f"exact-base delta, (ii) a Publicly Available upstream fork that {fork}, on the "
                f"fork's default branch or a clearly identified branch, tag, or release, listed "
                f"in the hosting platform's public fork network or linked publicly at the "
                f"Official Reporting Location, or (iii) a reproducible public patch report at "
                f"the Official Reporting Location identifying the exact upstream base {patch}. "
                f"Only if no usable official mechanism exists may You publish at another "
                f"Publicly Available location; convenience alone {fb} bypassing an available "
                f"official mechanism."
            )
        return (
            f"Section 11.3(c) (Upstream-First Mechanisms). Official mechanisms are (i) a public "
            f"pull request preserving complete Compliance Source or exact-base delta, (ii) a "
            f"Publicly Available upstream fork that {fork}, or (iii) a reproducible public patch "
            f"report identifying the exact upstream base {patch}. Only if no usable official "
            f"mechanism exists may You publish at another Publicly Available location; "
            f"convenience alone {fb} bypassing an available official mechanism."
        )

    if s == "11.3(d,e)":
        withdraw = "must not" if decl.get_bool("forbids_intentional_withdrawal") else "may"
        days = spell_days(decl.get_int("outside_interference_cure_days"))
        if is_rc4:
            return (
                f"Section 11.3(d,e) (Continuing Availability and Interference). You {withdraw} "
                f"intentionally withdraw, delete, rewrite history to erase, or render "
                f"inaccessible published Compliance Source (except where the complete material "
                f"remains independently preserved in an official upstream commit, pull request, "
                f"or report). If third-party interference, rejection, or accidental or "
                f"unintentional deletion or outage removes public access, You remain compliant "
                f"with no breach during the restoration window by restoring access or "
                f"republishing through another usable Section 11.3(c) mechanism (or, if none is "
                f"usable, another Publicly Available location) within {days} after becoming "
                f"aware or receiving written notice."
            )
        return (
            f"Section 11.3(d,e) (Continuing Availability and Interference). You {withdraw} "
            f"intentionally withdraw, delete, or render inaccessible published Compliance "
            f"Source (except where the complete material remains independently preserved in an "
            f"official upstream commit, pull request, or report). If interference outside Your "
            f"control removes public access, You remain compliant with no breach during the "
            f"outside-control window by republishing within {days} of becoming aware."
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
            f"{delegate} for the separately authorized acts."
        )

    if s == "11.6":
        disp = (
            "wherever its terms conflict with"
            if decl.get_str("election_displacement") == "conflict_only"
            else "regardless of any conflict with"
        )
        if is_rc4:
            return (
                f"Section 11.6 (Secondary License Election). When Section 3.3 permits combining "
                f"or electing a Secondary License, that Secondary License controls both the "
                f"combining distribution under Section 3.3 and any recipient's subsequent "
                f"distribution of that copy {disp} this License; however, combining, electing, "
                f"or re-acquiring a copy does not excuse or extinguish Section 11.3 for "
                f"Modifications You created, commissioned, or control prior to or outside a "
                f"downstream Secondary License election. Except as stated in the preceding "
                f"sentence, restrictions impermissible under the elected Secondary License do "
                f"not survive valid election, while notices must be preserved to the extent "
                f"that license permits."
            )
        return (
            f"Section 11.6 (Secondary License Election). When Section 3.3 permits a recipient "
            f"to elect a Secondary License, that Secondary License controls the recipient's "
            f"distribution of that copy {disp} this License; restrictions impermissible under "
            f"the elected Secondary License do not survive election, while notices must be "
            f"preserved to the extent that license permits."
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
            "should avoid publishing"
            if decl.get_bool("agent_avoids_publishing_secrets")
            else "may freely publish"
        )
        return (
            f"Section 11.7 & Exhibit C (AI Coding Agent Notice). Adopting projects, distributors "
            f"of Source Code Form, and publishers of source archives or repositories under "
            f"Sections 3.2 or 11.3 {inc} the complete Exhibit C notice. An automated agent "
            f"{party} a contracting party merely by reading Exhibit C, and Exhibit C guidance "
            f"creates no additional license conditions, damages, or remedies beyond "
            f"Section 11.7(a). Under Exhibit C guidance, an agent {confirm} before publishing "
            f"and {secrets} secrets, credentials, or personal data."
        )

    raise KeyError(f"Unsupported section {s!r}")


def compile_document_legalese(program: Program) -> str:
    """Compile a full validated .flaw program into a standalone human-legalese document."""
    validate_program(program)
    source_rel = (
        "formal/lang/rc3.flaw"
        if program.edition == "rc3"
        else f"formal/lang/{'rc4' if program.edition == 'rc4-draft' else program.edition}.flaw"
    )
    edition_desc = (
        "RC3 baseline; companion to `LICENSE`"
        if program.edition == "rc3"
        else f"`{program.edition}` candidate; companion to `generated/{program.edition}/LICENSE`"
    )
    lines: list[str] = [
        f"# {program.title} — Compiled Operative Legalese ({program.edition})",
        "",
        f"Compiled deterministically from typed `.flaw` legal logic statements "
        f"(`{source_rel}`) into idiomatic operative legal English with strict "
        f"bidirectional AST round-trip recovery and Lean 4 semantic verification "
        f"({edition_desc}).",
        "",
    ]
    for decl in program.clauses:
        spec = SCHEMA_BY_SECTION[decl.section]
        lean_ref = (
            spec.lean_theorem
            if program.edition == "rc3"
            else decl.get_str("lean_predicate")
        )
        lines.append(f"## §{decl.section} — {decl.name} ({decl.kind.value})")
        lines.append("")
        lines.append(compile_clause_legalese(decl, edition=program.edition))
        lines.append("")
        lines.append(f"_Verified Lean semantics: `{lean_ref}`._")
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
            r"grants take effect (on the date|strictly after the date) "
            r"that Contributor first distributes such Contribution\.",
            paragraph,
        )
        return {"effective_boundary": "inclusive" if m[1] == "on the date" else "strict"}

    if section == "2.3":
        m = _match(
            section,
            r"Section 2\.3 \(Patent Grant Exclusions\)\. No patent license is granted "
            r"(for code that a Contributor has removed from Covered Software|"
            r"\(while still covering code that a Contributor has removed from Covered Software\)), "
            r"for infringements caused by Your and any other third party's modifications of "
            r"Covered Software "
            r"(or by combinations of its Contributions with other software outside its "
            r"Contributor Version|"
            r"\(while still covering combinations of its Contributions with other software "
            r"outside its Contributor Version\)), "
            r"(or under Patent Claims infringed by Covered Software in the absence of its "
            r"Contributions|"
            r"\(while still covering Patent Claims infringed by Covered Software in the "
            r"absence of its Contributions\))\.",
            paragraph,
        )
        return {
            "excludes_removed_code": m[1].startswith("for code"),
            "excludes_external_combinations": m[2].startswith("or by combinations"),
            "excludes_independent_infringement": m[3].startswith("or under Patent"),
        }

    if section == "2.7":
        m = _match(
            section,
            r"Section 2\.7 \(Conditions of Grants\)\. Sections 3\.1 through 3\.4 are conditions "
            r"of both grants, whereas Sections 11\.3 and 11\.7\(a\) are "
            r"(conditions of the copyright grant in Section 2\.1\(a\) only and are not conditions "
            r"of the patent grant in Section 2\.1\(b\)|"
            r"conditions of both the copyright grant in Section 2\.1\(a\) and the patent grant "
            r"in Section 2\.1\(b\))\."
            r"(?: For clarity, a failure to comply solely with Section 11\.3(?:, Section "
            r"11\.7\(a\), or both| or Section 11\.7\(a\)) does not condition or terminate the "
            r"patent license in Section 2\.1\(b\), even if that failure also implicates "
            r"Sections 3\.1, 3\.2, 3\.3, or 3\.4\.)?",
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
            r"Code Form must remain governed by this License, inform recipients how to obtain a "
            r"copy and include the full License text, and You (may not|may) restrict or alter "
            r"the recipients' rights in that Source Code Form\.",
            paragraph,
        )
        return {"forbids_source_restriction": m[1] == "may not"}

    if section == "3.2":
        m = _match(
            section,
            r"Section 3\.2 \(Executable Distribution\)\. Covered Software distributed in "
            r"Executable Form must also be made available in Source Code Form under Section "
            r"(3\.1|3\.4), informing recipients how to obtain it in a timely manner by reasonable "
            r"means for (no more than|strictly less than) the cost of distribution, provided that "
            r"any separate executable license "
            r"(does not attempt to limit or alter|may limit or alter) "
            r"the recipients' rights in the Source Code Form\.",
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
            r"Section 3\.4 \(Notice Integrity\)\. You (may not|may) remove or alter the "
            r"substance of any license notice in Source Code Form, except for necessary factual "
            r"corrections, or relocating or removing a source-file pointer to the AI Coding "
            r"Agent Notice while keeping the complete notice required by Section 11\.7\(a\) "
            r"included\.",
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
        m_rc3 = re.fullmatch(
            r"Section 5\.1 \(Termination and Cure\)\. For a first, non-willful breach with "
            r"respect to a particular Contributor, Your rights from that Contributor reinstate "
            r"provisionally when You become compliant\. That reinstatement becomes ongoing if "
            r"\(a\) the Contributor does not notify You within ([a-z-]+(?: [a-z-]+)*) \((\d+)\) "
            r"days? after You become compliant, or \(b\) the Contributor notifies You and You "
            r"become compliant within ([a-z-]+(?: [a-z-]+)*) \((\d+)\) days? after receiving the "
            r"notice\. Reinstatement is prospective only and does not release claims for earlier "
            r"unlicensed acts\. After a willful or repeat breach following notice, terminated "
            r"rights reinstate only if the affected Contributor expressly reinstates them in "
            r"writing\.",
            paragraph.strip(),
        )
        if m_rc3 is not None:
            return {
                "notice_days": _parse_spelled_int(m_rc3[1], m_rc3[2]),
                "cure_days": _parse_spelled_int(m_rc3[3], m_rc3[4]),
                "repeat_or_willful_requires_writing": True,
            }
        m_rc4 = _match(
            section,
            r"Section 5\.1 \(Termination and Cure\)\. Rights conditioned on a term \(as stated in "
            r"Section 2\.7\) terminate automatically upon non-compliance and reinstate "
            r"provisionally with respect to a particular Contributor when You become compliant "
            r"with that term\. If You have not previously received notice of non-compliance from "
            r"that Contributor, that reinstatement becomes ongoing \(and cannot be defeated by "
            r"written final termination\) if \(a\) that Contributor does not notify You of the "
            r"non-compliance prior to ([a-z-]+(?: [a-z-]+)*) \((\d+)\) days? after compliance, "
            r"or \(b\) You are already compliant when that first notice arrives or become "
            r"compliant within ([a-z-]+(?: [a-z-]+)*) \((\d+)\) days? after receiving it\. For a "
            r"repeat violation after prior notice or a late cure, provisional reinstatement "
            r"converts to ongoing ([a-z-]+(?: [a-z-]+)*) \((\d+)\) days? after You both become "
            r"compliant and notify that Contributor in writing of compliance, unless that "
            r"Contributor explicitly and finally terminates those rights in writing \(whether "
            r"before or within that sixty-day period\), in which case they remain terminated "
            r"unless expressly reinstated in writing\. Reinstatement is prospective only and does "
            r"not release claims for earlier unlicensed acts\.",
            paragraph,
        )
        notice_a = _parse_spelled_int(m_rc4[1], m_rc4[2])
        cure_val = _parse_spelled_int(m_rc4[3], m_rc4[4])
        notice_b = _parse_spelled_int(m_rc4[5], m_rc4[6])
        if notice_a != notice_b:
            raise ValueError(
                f"Section 5.1: conflicting notice_days ({notice_a} vs {notice_b})"
            )
        return {
            "notice_days": notice_a,
            "cure_days": cure_val,
            "repeat_or_willful_requires_writing": False,
        }

    if section == "5.2":
        m = _match(
            section,
            r"Section 5\.2 \(Patent Litigation Termination\)\. Initiating patent litigation "
            r"alleging that a Contributor Version directly or indirectly infringes any patent "
            r"\((excluding|including) declaratory judgment actions, counter-claims, and "
            r"cross-claims\) terminates Your rights from "
            r"(any and all Contributors|only the sued Contributor)\.",
            paragraph,
        )
        return {
            "excludes_defensive_claims": m[1] == "excluding",
            "terminates_all_contributors": m[2] == "any and all Contributors",
        }

    if section == "5.3":
        m = _match(
            section,
            r"Section 5\.3 \(Survival of End-User Licenses\)\. End-user license agreements "
            r"\(excluding distributors and resellers\) validly granted by You or Your "
            r"distributors (strictly prior to termination|on or prior to termination) survive "
            r"termination of Your rights under this License\.",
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
            r"occurs when You \(or a person acting under Your authority\) receive or become "
            r"entitled to consideration involving a version of Modified Covered Software that "
            r"You created, commissioned, or control through: \(a\) selling or transferring it "
            r"or a product embodying it; \(b\) providing a commercial or hosted service that the "
            r"version (Materially Enables|merely touches); \(c\) internal use that "
            r"(Materially Enables|merely touches) a monetized offering; or \(d\) tied funding "
            r"for an offering that the version (Materially Enables|merely touches)\. Private "
            r"non-monetized development, bona fide education or media commentary \(provided it "
            r"does not sell or provide for consideration usable Modified Covered Software, "
            r"access to it, or a commercial product, service, or deliverable it Materially "
            r"Enables\), and unrestricted donations (are not|are) Monetization Events; "
            r"intra-group, exclusive-contractor, and passive-reseller rules apply separately\.",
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
            r"of (?:Your principal place of business|the acting entity's principal place of "
            r"business \(or residence for an individual, or UTC if none\))\), its complete "
            r"Compliance Source is Publicly Available through a mechanism in Section "
            r"(11\.3\(c\)|11\.3\(g\))\."
            r"(?: Where consideration or tied funding is received or becomes due before a "
            r"version exists or is placed into monetized use, its deadline is no later than the "
            r"date it is first deployed, distributed, or used to develop, fulfill, or operate the "
            r"monetized offering\.)?",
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
            r"public pull request (?:independently )?preserving complete Compliance Source or "
            r"exact-base delta, \(ii\) a Publicly Available upstream fork that "
            r"(identifies the exact upstream commit or release|"
            r"may optionally identify the exact upstream commit or release)"
            r"(?:, on the fork's default branch or a clearly identified branch, tag, or release)?"
            r"(?:, listed in the hosting platform's public fork network or linked publicly at "
            r"the Official Reporting Location)?, or \(iii\) a "
            r"reproducible public patch report(?: at the Official Reporting Location)? "
            r"identifying the exact upstream base "
            r"(accompanied by a short description of the Modifications|"
            r"without requiring any description of the Modifications)\. Only if no usable "
            r"official mechanism exists may You publish at another Publicly Available location; "
            r"convenience alone (does not permit|permits) bypassing an available official "
            r"mechanism\.",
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
            r"(must not|may) intentionally withdraw, delete, (?:rewrite history to erase, )?or "
            r"render inaccessible published Compliance Source \(except where the complete "
            r"material remains independently preserved in an official upstream commit, pull "
            r"request, or report\)\. If (?:interference outside Your control|third-party "
            r"interference, rejection, or accidental or unintentional deletion or outage) "
            r"removes public access, You remain compliant with no breach during the "
            r"(?:outside-control|restoration) window by (?:restoring access or )?republishing"
            r"(?: through another usable Section 11\.3\(c\) mechanism \(or, if none is usable, "
            r"another Publicly Available location\))? "
            r"within ([a-z-]+(?: [a-z-]+)*) \((\d+)\) days? "
            r"(?:of becoming aware|after becoming aware or receiving written notice)\.",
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
            r"for the separately authorized acts\.",
            paragraph,
        )
        return {
            "required_holders": "all" if m[1] == "every" else "any",
            "delegated_representative_allowed": m[2] is not None,
        }

    if section == "11.6":
        m = _match(
            section,
            r"Section 11\.6 \(Secondary License Election\)\. When Section 3\.3 permits "
            r"(?:a recipient to elect|combining or electing) a Secondary License, that Secondary "
            r"License controls (?:the recipient's distribution|both the combining distribution "
            r"under Section 3\.3 and any recipient's subsequent distribution) of that copy "
            r"(wherever its terms conflict with|regardless of any conflict with) this License; "
            r"(?:however, combining, electing, or re-acquiring a copy does not excuse or "
            r"extinguish Section 11\.3 for Modifications You created, commissioned, or control "
            r"prior to or outside a downstream Secondary License election\. Except as stated in "
            r"the preceding sentence, restrictions|restrictions) impermissible under the elected "
            r"Secondary License do not survive (?:valid )?election, while notices must be "
            r"preserved to the extent that license permits\.",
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
            r"Section 11\.7 & Exhibit C \(AI Coding Agent Notice\)\. Adopting projects, "
            r"distributors of Source Code Form, and publishers of source archives or "
            r"repositories under Sections 3\.2 or 11\.3 "
            r"(must include|may optionally include) the complete Exhibit C notice\. "
            r"An automated agent (is not|is) a contracting party merely by reading Exhibit C, "
            r"and Exhibit C guidance creates no additional license conditions, damages, or "
            r"remedies beyond Section 11\.7\(a\)\. Under Exhibit C guidance, an agent "
            r"(must ask its operator to confirm authority|"
            r"need not ask its operator to confirm authority) before publishing and "
            r"(should avoid publishing|may freely publish) secrets, credentials, or personal "
            r"data\.",
            paragraph,
        )
        return {
            "inclusion_required": m[1] == "must include",
            "agent_is_guidance_only": m[2] == "is not",
            "agent_must_confirm_operator": m[3].startswith("must"),
            "agent_avoids_publishing_secrets": m[4].startswith("should avoid"),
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
