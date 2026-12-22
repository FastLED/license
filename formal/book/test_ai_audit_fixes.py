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

    # LIT-4 / OEM-2 / R2: §11.1 contractor safe harbor is symmetric for both parties across (a–d).
    assert "performed exclusively on behalf of a commissioning party" in flat
    assert "is by itself a Monetization Event for either party" in flat

    # OEM-1 / Reader Case J: §11.2 has explicit C/C++ #include & macro-invocation safe harbor.
    assert "#include" in flat
    assert "public API macros" in flat or "public API macro" in flat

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
