"""RED -> GREEN tests for multi-edition compilation, backwards compatibility, and semantic diffs."""

from dataclasses import replace

import pytest

from formal.book.compiler import assemble, load
from formal.book.grammar import WORDS

CANONICAL = {name: next(iter(values)) for name, values in WORDS.items()}


def test_edition_registry_and_non_rc3_compilation() -> None:
    from formal.book.editions import EDITIONS, build_edition

    assert "rc3" in EDITIONS
    assert "rc4-draft" in EDITIONS
    rc3_out = build_edition(EDITIONS["rc3"], CANONICAL)
    assert rc3_out.edition.id == "rc3"
    assert rc3_out.edition.rc3_layout is True

    draft_rules = CANONICAL | {"interference": "31"}
    draft_out = build_edition(EDITIONS["rc4-draft"], draft_rules)
    assert draft_out.edition.id == "rc4-draft"
    assert draft_out.edition.rc3_layout is False
    assert "LicenseRef-FastLED-Reciprocal-1.0-rc4-draft" in draft_out.text
    assert "LicenseRef-FastLED-Reciprocal-1.0-rc3" not in draft_out.text
    assert "thirty-one (31) days" in draft_out.text


def test_backwards_compatibility_invariants() -> None:
    from formal.book.editions import EDITIONS, build_edition, check_compatibility

    rc3_out = build_edition(EDITIONS["rc3"], CANONICAL)
    draft_out = build_edition(EDITIONS["rc4-draft"], CANONICAL)
    ok_report = check_compatibility(rc3_out, draft_out)
    assert ok_report.ok, ok_report.violations

    # Dropping a section must be caught as a breaking incompatibility.
    missing_sec = [n for n in draft_out.book if n.key != "11.3(e)"]
    bad_sec = replace(draft_out, book=missing_sec)
    rep_sec = check_compatibility(rc3_out, bad_sec)
    assert not rep_sec.ok
    assert any("11.3(e)" in v for v in rep_sec.violations)

    # Renaming/dropping a defined term must be caught.
    renamed_book = [
        replace(n, body=n.body.replace('"Monetization Event"', '"Revenue Trigger"'))
        if n.key == "11.1.event"
        else n
        for n in draft_out.book
    ]
    bad_term = replace(
        draft_out, book=renamed_book, text=assemble(renamed_book, CANONICAL, rc3_layout=False)
    )
    rep_term = check_compatibility(rc3_out, bad_term)
    assert not rep_term.ok
    assert any("Monetization Event" in v for v in rep_term.violations)

    # Recycling the frozen 1.0-rc3 SPDX identifier in a non-RC3 edition must be rejected.
    recycled = replace(
        draft_out,
        text=draft_out.text.replace(
            "LicenseRef-FastLED-Reciprocal-1.0-rc4-draft",
            "LicenseRef-FastLED-Reciprocal-1.0-rc3",
        ),
    )
    rep_id = check_compatibility(rc3_out, recycled)
    assert not rep_id.ok
    assert any("1.0-rc3" in v for v in rep_id.violations)


def test_semantic_and_textual_diff_report() -> None:
    from formal.book.editions import EDITIONS, build_edition, diff_editions

    rc3_out = build_edition(EDITIONS["rc3"], CANONICAL)
    draft_rules = CANONICAL | {"interference": "31", "omitted": "later"}
    draft_out = build_edition(EDITIONS["rc4-draft"], draft_rules)

    report = diff_editions(rc3_out, draft_out)
    assert "## Lean rule changes" in report
    assert "interference" in report
    assert "thirty (30) days" in report and "thirty-one (31) days" in report
    assert "omitted" in report
    assert "## Affected clauses" in report
    assert "11.3(e)" in report and "10.2.versions" in report
    assert "## Affected scenarios & predicates" in report
    assert "## Affected quickstart steps" in report


def test_clause_named_recovery_diagnostic() -> None:
    from formal.book.compiler import recover

    book = load()
    text = assemble(book, CANONICAL)
    broken = text.replace(
        "upstream commit or release from which it was derived",
        "wrong base text",
        1,
    )
    assert broken != text
    with pytest.raises(ValueError, match=r"11\.3\(c\)\(ii\).*clauses/reciprocity\.md#L"):
        recover(book, broken)


def test_rc4_draft_derives_rules_from_rc4_flaw_and_resolves_30_and_31() -> None:
    from formal.book.editions import EDITIONS, build_edition, diff_editions

    rc3_out = build_edition(EDITIONS["rc3"], CANONICAL)
    rc4_out = build_edition(EDITIONS["rc4-draft"], CANONICAL)

    # Rules come from formal/lang/rc4.flaw (#30/#31).
    assert rc4_out.rules["control"] == "inclusive"
    assert rc4_out.rules["repeat_writing"] == "even_if"

    # #31: 50/50 JV control boundary closed.
    flat = " ".join(rc4_out.text.split())
    assert "at least fifty percent (50%)" in flat
    # #30 & #31: §5.1 aligned with §2.7, no vacuous already-compliant sentence, no willful cliff.
    assert "conditioned on a term (as stated in Section 2.7)" in flat
    assert "If You were already compliant when notice arrived" not in flat
    assert "after a willful violation" not in flat
    assert "explicit written final termination" in flat
    # #31: §11.6 combiner-and-recipient clarity, shim guard, discoverable fork.
    assert "both the combining distribution under Section 3.3" in flat
    assert "unpublished shim, wrapper, or binary component" in flat
    assert "public fork network" in flat

    # Semantic diff reports both Lean rule changes and affected scenarios/steps.
    diff = diff_editions(rc3_out, rc4_out)
    assert "`control`" in diff
    assert "`repeat_writing`" in diff
    assert "No Lean normative rule values changed." not in diff
