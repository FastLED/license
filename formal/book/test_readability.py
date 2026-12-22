"""RED -> GREEN tests for plain-text readability lints and RC4+ readability polish."""

from formal.book.editions import EDITIONS, build_edition, check_compatibility
from formal.book.grammar import WORDS

CANONICAL = {name: next(iter(values)) for name, values in WORDS.items()}


def test_readability_linter_flags_rc3_legacy_defects() -> None:
    """Frozen RC3 intentionally carries legacy defects the linter must detect."""
    from formal.book.readability import check_readability

    rc3 = build_edition(EDITIONS["rc3"], CANONICAL)
    report = check_readability(rc3)
    assert not report.ok
    codes = {f.code for f in report.findings}
    assert "LINE_WIDTH" in codes
    assert "TRAILING_WHITESPACE" in codes
    assert "LONG_SENTENCE" in codes
    assert "GUIDE_ROUTE_PARITY" in codes


def test_rc4_draft_passes_all_readability_and_backwards_compat_gates() -> None:
    """RC4 draft must pass every readability gate while preserving Lean semantics & RC3 compat."""
    from formal.book.readability import check_readability

    rc3 = build_edition(EDITIONS["rc3"], CANONICAL)
    rc4 = build_edition(EDITIONS["rc4-draft"], CANONICAL)

    compat = check_compatibility(rc3, rc4)
    assert compat.ok, compat.violations

    report = check_readability(rc4)
    assert report.ok, "\n".join(f"{f.code} [{f.unit}]: {f.message}" for f in report.findings)
    # Verify key readability improvements directly.
    assert max(len(line) for line in rc4.text.splitlines()) <= 80
    assert "Additional Reciprocal Terms definitions appear in Section 11.1." in rc4.text
    assert "public pull request" in rc4.text.lower()
    assert "public fork" in rc4.text.lower()
    assert "patch report" in rc4.text.lower()
    assert "Fork that Upstream Repository." not in rc4.text
