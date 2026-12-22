"""RED -> GREEN regression tests for Round-1 blinded adversarial AI audit findings."""

from __future__ import annotations

from pathlib import Path

from formal.book.editions import EDITIONS, build_edition
from formal.book.grammar import WORDS
from formal.book.guide import guide, markdown
from formal.book.readability import check_readability

CANONICAL = {name: next(iter(values)) for name, values in WORDS.items()}


def test_rc4_draft_fixes_round1_adversarial_drafting_bugs() -> None:
    rc4 = build_edition(EDITIONS["rc4-draft"], CANONICAL)
    text = rc4.text
    flat = " ".join(text.split())

    # LIT-6: §2.3 trademark scope harmonized with §11.5.
    assert "Section 3.4 and Section 11.5" in flat

    # LIT-10 / LH-7: §11.1(ii) removes 'non-educational' EdTech commercial loophole.
    assert "non-educational commercial product" not in flat

    # LIT-4 / OEM-2 / R2 / R3-6 / R4-3: §11.1 contractor safe harbor is symmetric for both parties.
    assert "commissioning party exclusively for that party's internal development" in flat
    assert "is not by itself a Monetization Event for either party" in flat

    # OEM-1 / Reader Case J / R3: §11.2 has explicit C/C++ #include & macro-invocation safe harbor.
    assert "#include" in flat
    assert "invoking macros" in flat

    # LIT-8 / OEM-9: §11.3(e) covers unintentional/accidental loss of access.
    assert "unintentional" in flat or "accidental" in flat

    # LIT-7 / OEM-7: §11.7(a) fixes missing indent and adds delta-PR / URL-pointer clarity.
    assert "\npart of this License. The initial Contributor" not in text
    assert "exact upstream base already" in flat

    # Readability lint must still pass with 0 findings on rc4-draft!
    report = check_readability(rc4)
    assert report.ok, f"rc4-draft readability findings: {report.findings}"


def test_guide_step8_preserves_exhibit_c_for_non_distributing_saas_adopters() -> None:
    """OEM-4: Internal/SaaS adopters who do not ship copies must not bypass Exhibit C (§11.7(a))."""
    rc4 = build_edition(EDITIONS["rc4-draft"], CANONICAL)
    steps = guide(CANONICAL, spans=rc4.spans, version_label="1.0-rc4-draft")
    step8 = steps[7]
    no_copy_choice = step8.choices[0]
    assert "Exhibit C" in no_copy_choice.action
    assert "11.7(a)" in no_copy_choice.action

    # Verify rc4-draft QUICKSTART has valid in-bounds line anchors (no past-EOF L820 links).
    rc4_lines = len(rc4.text.splitlines())
    md = markdown(steps, version_label="1.0-rc4-draft")
    assert "1.0-rc4-draft" in md
    for step in steps:
        assert 1 <= step.start <= step.end <= rc4_lines, (
            f"Step {step.question!r} line range {step.start}-{step.end} exceeds {rc4_lines}"
        )


def test_ai_audit_protocol_replaces_human_gate() -> None:
    assert not Path("formal/book/HUMAN-AUDIT.md").exists(), "HUMAN-AUDIT.md must be replaced"
    ai_audit = Path("formal/book/AI-AUDIT.md")
    assert ai_audit.is_file(), "formal/book/AI-AUDIT.md missing"
    content = ai_audit.read_text(encoding="utf8")
    assert "Round 1" in content
    for persona in (
        "Hostile Loophole Hunter",
        "Adversarial OEM Adopter",
        "Hostile Litigator Auditor",
        "Blinded Reader Tester",
    ):
        assert persona in content
    for tag in ("LIT-5", "OEM-1", "OEM-4", "LH-1", "LH-3", "LH-9"):
        assert tag in content


def test_round3_adversarial_fixes_on_rc4_license_guide_and_compiled_legalese() -> None:
    """RED -> GREEN regressions for all Round-3 Critical/High blinded audit findings."""
    from formal.lang.legalese import compile_document_legalese
    from formal.lang.parser import parse_file

    rc4 = build_edition(EDITIONS["rc4-draft"], CANONICAL)
    flat = " ".join(rc4.text.split())

    # R3-3: §3.3 + §11.6 blocks LGPL/GPL combiner & round-trip laundering of own Modifications.
    assert "does not excuse or extinguish Section 11.3 for Modifications" in flat
    assert "re-acquiring a copy" in flat

    # R3-4: §2.7 firewall stops §§3.1-3.4 from sweeping §11.3/§11.7(a) into patents.
    assert "does not condition or terminate the patent license" in flat

    # R3-5: §5.1 protects first-time cure (including pre-notice) from veto, anchors 60-day clock
    # to compliance + written compliance notice for repeat/late cures, and covers pre-cure term.
    assert "already compliant when that first notice arrives" in flat
    assert "cannot be defeated by written final termination" in flat
    assert "notify that Contributor in writing" in flat
    assert "whether before or within that sixty-day period" in flat
    assert "prior to sixty (60) days after compliance" in flat
    assert "Except as stated in the preceding sentence" in flat
    assert "internal development or supply chain" in flat

    # R3-6: Pre-order/prepaid-subscription deadline guard & narrowed contractor safe harbor.
    assert "before a version exists or is placed into monetized use" in flat
    assert "created at the direction of, commissioned by, or controlled by" in flat

    # R3-7: Balanced shim guard closes 'undisclosed' word-game without trapping NDA silicon SDKs.
    assert "unpublished shim, wrapper, or binary component" in flat
    assert "silicon-SDK" in flat or "silicon SDK" in flat

    # R3-8 & R4: Step 3 avoids shadowing contractors AND §11.1(ii) education/media;
    # Step 6 includes pre-order rule; Step 9 covers combiner; Step 11 notes no extra remedies;
    # Step 12 anchors 60-day clock.
    rc4_steps = guide(rc4.rules, spans=rc4.spans, version_label="1.0-rc4-draft")
    assert "contractor" in rc4_steps[2].choices[0].condition.lower()
    assert "11.1(ii)" in rc4_steps[2].choices[1].condition.lower()
    assert "pre-orders" in rc4_steps[5].choices[0].action.lower()
    assert "combiner" in rc4_steps[8].choices[0].condition.lower() or "combine" in (
        rc4_steps[8].choices[0].condition.lower()
    )
    assert "no additional license conditions" in rc4_steps[10].choices[0].action.lower()
    assert "written notice of compliance" in rc4_steps[11].choices[0].action.lower()

    # R3-1, R3-2 & R4: rc4-draft COMPILED-LEGALESE.md has ZERO stale RC3.* citations & full parity.
    rc4_prog = parse_file(Path("formal/lang/rc4.flaw"))
    compiled_md = compile_document_legalese(rc4_prog)
    assert "RC3." not in compiled_md, "Stale RC3.* Lean citations leaked into rc4-draft legalese"
    assert "RC4.cureStatus" in compiled_md
    assert "does not excuse or extinguish Section 11.3" in compiled_md
    assert "Except as stated in the preceding sentence" in compiled_md
    assert "before a version exists or is placed into monetized use" in compiled_md
    assert "accidental or unintentional" in compiled_md
    assert "public fork network" in compiled_md
    assert "default branch or a clearly identified branch" in compiled_md
    assert "any patent, (" not in compiled_md
    assert "or residence for an individual, or UTC if none" in compiled_md

    # Readability lint must still pass with 0 findings on rc4-draft.
    report = check_readability(rc4)
    assert report.ok, f"rc4-draft readability findings: {report.findings}"
