"""RED -> GREEN tests for the compilable .flaw legal language -> Lean 4 + human legalese."""

from __future__ import annotations

import os
import shutil
from pathlib import Path

import pytest

from formal.lang.ast import ClauseKind, mutate_field, semantic_fields, validate_program
from formal.lang.lean_backend import (
    emit_lean_module,
    to_slots,
    verify_with_lean,
)
from formal.lang.legalese import (
    compile_clause_legalese,
    compile_document_legalese,
    decompile_document_legalese,
)
from formal.lang.parser import ParseError, parse_file, parse_source, pretty_print

ROOT = Path(__file__).resolve().parent.parent.parent
RC3_FLAW = ROOT / "formal/lang/rc3.flaw"
RC4_FLAW = ROOT / "formal/lang/rc4.flaw"


def _has_lean() -> bool:
    return bool(os.environ.get("LEAN") or shutil.which("lean"))


def test_parse_and_validate_rc3_flaw() -> None:
    program = parse_file(RC3_FLAW)
    assert program.edition == "rc3"
    assert len(program.clauses) == 20
    kinds = {c.kind for c in program.clauses}
    assert kinds == {
        ClauseKind.DEFINITION,
        ClauseKind.RULE,
        ClauseKind.CONDITION,
        ClauseKind.PROHIBITION,
        ClauseKind.OBLIGATION,
    }
    validate_program(program)
    # Source pretty-printer round-trips cleanly back to the identical semantic AST.
    reparsed = parse_source(pretty_print(program), filename="<roundtrip>")
    assert semantic_fields(reparsed) == semantic_fields(program)


def test_parser_reports_line_and_column_on_syntax_error() -> None:
    bad = 'license "Broken" edition rc3 {\n  rule bad @1.1 {\n    flag: true\n  }\n}\n'
    with pytest.raises(ParseError, match=r"<bad>:4:"):
        parse_source(bad, filename="<bad>")


def test_validator_rejects_out_of_range_and_contradictory_values() -> None:
    program = parse_file(RC3_FLAW)
    bad_pct = mutate_field(program, "1.14", "ownership_percent", 150)
    with pytest.raises(ValueError, match="ownership_percent"):
        validate_program(bad_pct)

    bad_days = mutate_field(program, "5.1", "cure_days", 0)
    with pytest.raises(ValueError, match="cure_days"):
        validate_program(bad_days)


def test_compile_and_decompile_idiomatic_human_legalese_roundtrip() -> None:
    program = parse_file(RC3_FLAW)
    rendered = compile_document_legalese(program)
    # Must read like idiomatic legal prose, never raw AST/code syntax.
    assert "Section 11.3(a)" in rendered
    assert "on or before the date of the earliest Monetization Event" in rendered
    assert "only if" in rendered
    assert "{" not in rendered and "}" not in rendered
    assert "{{" not in rendered

    recovered = decompile_document_legalese(rendered)
    assert recovered == semantic_fields(program)


def test_compiled_legalese_preserves_round1_adversarial_fidelity_invariants() -> None:
    """LIT-5 / OEM-4 / LH-9 regression checks against prose drift."""
    program = parse_file(RC3_FLAW)
    rendered = compile_document_legalese(program)

    # Honest header (no misleading 'zero prose templates' claim).
    assert "zero prose templates" not in rendered
    # §2.2 exact wording ('on the date', not 'on or after').
    assert "take effect on the date that Contributor first distributes" in rendered
    # §2.3 must exclude BOTH Your and any third party's modifications, with no double negative.
    assert "Your and any other third party's modifications" in rendered
    assert "excluding combinations" not in rendered
    # §3.2 timely manner, recipient notice, reasonable means, deontic 'provided that'.
    assert "in a timely manner" in rendered
    assert "by reasonable means" in rendered
    assert "provided that any separate executable license" in rendered
    # §11.7 includes SaaS/§11.3 publishers and preserves advisory 'should avoid publishing'.
    assert "publishers of source archives or repositories under Sections 3.2 or 11.3" in rendered
    # §5.1 faithful provisional -> ongoing cure semantics + prospective only.
    assert "reinstate provisionally when You become compliant" in rendered
    assert "becomes ongoing if" in rendered
    assert "prospective only" in rendered
    # §5.2 Contributor Version + counter-claims and cross-claims.
    assert "Contributor Version directly or indirectly" in rendered
    assert "counter-claims, and cross-claims" in rendered
    # §5.3 excludes distributors and resellers + includes Your distributors.
    assert "(excluding distributors and resellers)" in rendered
    assert "by You or Your distributors" in rendered
    # §11.1 retains actor nexus and education/media commercial carve-back.
    assert "created, commissioned, or control" in rendered
    assert "commercial product, service, or deliverable" in rendered
    # §11.3(c) retains fallback route when no official route is usable.
    assert "another Publicly Available location" in rendered
    # §11.3(g) must not inject an un-drafted 'and version' restriction.
    assert "for the specific acts and version" not in rendered
    # §11.7 preserves advisory 'should avoid publishing' (not 'must avoid').
    assert "should avoid publishing" in rendered
    assert "must avoid publishing" not in rendered


def test_custom_edited_flaw_compiles_new_legalese_and_roundtrips() -> None:
    """Editing the .flaw logic compiles brand-new idiomatic legalese directly from AST."""
    program = parse_file(RC3_FLAW)
    edited = mutate_field(program, "1.14", "ownership_percent", 51)
    edited = mutate_field(edited, "5.1", "cure_days", 45)
    edited = mutate_field(edited, "11.3(g)", "delegated_representative_allowed", False)
    edited = mutate_field(edited, "11.3(a)", "deadline_boundary", "strict")
    validate_program(edited)

    legalese = compile_document_legalese(edited)
    assert "fifty-one percent (51%)" in legalese
    assert "forty-five (45) days" in legalese
    assert "authorized representative" not in compile_clause_legalese(
        edited.clause("11.3(g)")
    )
    assert "strictly before the date of the earliest Monetization Event" in legalese

    recovered = decompile_document_legalese(legalese)
    assert recovered == semantic_fields(edited)


def test_every_semantic_mutation_changes_legalese_and_roundtrips() -> None:
    program = parse_file(RC3_FLAW)
    base_doc = compile_document_legalese(program)
    slots = to_slots(program)
    assert len(slots) == 41

    from formal.lang.ast import all_mutations

    mutations = all_mutations(program)
    assert len(mutations) == 41
    for label, mutated in mutations:
        mut_doc = compile_document_legalese(mutated)
        assert mut_doc != base_doc, f"Mutation {label} produced identical legalese!"
        recovered = decompile_document_legalese(mut_doc)
        assert recovered == semantic_fields(mutated), (
            f"Decompiler failed to recover mutated AST for {label}"
        )


def test_emit_lean_module_contains_proof_obligations() -> None:
    program = parse_file(RC3_FLAW)
    lean_src = emit_lean_module(program)
    assert "def compiledRules : Book.Rules :=" in lean_src
    assert "theorem compiledMatchesRC3 : compiledRules = Book.rc3 := by rfl" in lean_src
    assert "theorem compiledHasAll41Slots : (encode compiledRules).length = 41 := by rfl" in (
        lean_src
    )
    assert "sorry" not in lean_src
    assert "\naxiom " not in lean_src


@pytest.mark.skipif(not _has_lean(), reason="Lean 4.29.1 not available")
def test_lean_verifies_compiled_rc3_and_rejects_all_41_mutations() -> None:
    program = parse_file(RC3_FLAW)
    report = verify_with_lean(program, check_mutations=True)
    assert report.lean_theorem_verified is True
    assert report.slots_matched_rc3 is True
    assert report.mutations_checked == 41
    assert report.mutations_rejected == 41
    assert report.rc3_sha256_matched is True


def test_parse_compile_and_mutate_rc4_flaw() -> None:
    assert RC4_FLAW.is_file(), "formal/lang/rc4.flaw must exist as first-class RC4 source"
    rc3 = parse_file(RC3_FLAW)
    rc4 = parse_file(RC4_FLAW)
    assert rc4.edition == "rc4-draft"
    validate_program(rc4)
    # RC4 closes 50/50 JV control boundary and adopts proportionate §5.1 reinstatement (#30/#31).
    assert rc4.clause("1.14").get_str("ownership_comparator") == "at_least"
    assert rc4.clause("5.1").get_bool("repeat_or_willful_requires_writing") is False
    assert to_slots(rc4)["control"] == "inclusive"
    assert to_slots(rc4)["repeat_writing"] == "even_if"
    assert semantic_fields(rc4) != semantic_fields(rc3)

    legalese = compile_document_legalese(rc4)
    assert "at least fifty percent (50%)" in legalese
    assert "explicitly and finally terminates" in legalese
    assert decompile_document_legalese(legalese) == semantic_fields(rc4)

    from formal.lang.ast import all_mutations

    mutations = all_mutations(rc4)
    assert len(mutations) == 41
    for label, mutant in mutations:
        mut_doc = compile_document_legalese(mutant)
        assert mut_doc != legalese, f"RC4 mutation {label} produced identical legalese"
        assert decompile_document_legalese(mut_doc) == semantic_fields(mutant)


@pytest.mark.skipif(not _has_lean(), reason="Lean 4.29.1 not available")
def test_lean_verifies_compiled_rc4_and_rejects_all_41_mutations() -> None:
    program = parse_file(RC4_FLAW)
    lean_src = emit_lean_module(program)
    assert "theorem compiledMatchesRC4 : compiledRules = Book.rc4 := by rfl" in lean_src
    report = verify_with_lean(program, check_mutations=True)
    assert report.lean_theorem_verified is True
    assert report.slots_matched_rc3 is False
    assert report.mutations_checked == 41
    assert report.mutations_rejected == 41
