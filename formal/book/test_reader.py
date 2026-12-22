"""RED -> GREEN tests for the layered side-by-side reader, Pages landing, and readable coverage."""

import re

from formal.book.editions import EDITIONS, build_edition
from formal.book.grammar import WORDS
from formal.book.trace import TERMS

CANONICAL = {name: next(iter(values)) for name, values in WORDS.items()}


def test_layered_reader_html_and_markdown_structure() -> None:
    from formal.book.reader import render_landing_html, render_reader_html, render_reader_markdown

    compiled = build_edition(EDITIONS["rc3"], CANONICAL)
    html = render_reader_html(compiled)
    md = render_reader_markdown(compiled)
    landing = render_landing_html()

    # Zero network / external asset requests in all generated HTML views.
    for page in (html, landing):
        assert "fetch(" not in page
        assert not re.search(r'<(script|link|img)[^>]+https?://', page, re.IGNORECASE)

    # Every internal href="#clause-..." anchor must resolve to an existing id="clause-..." in HTML.
    ids = set(re.findall(r'id="(clause-[^"]+)"', html))
    hrefs = set(re.findall(r'href="#(clause-[^"]+)"', html))
    assert hrefs, "expected clickable internal clause cross-references"
    assert not (hrefs - ids), f"broken internal anchors: {sorted(hrefs - ids)}"

    # All 22 defined terms across §1 and §11.1 must be present in the inline glossary data.
    for term in TERMS:
        assert f'"{term}"' in html, f"missing glossary term {term!r} in READER.html"

    # Every Lean-proved normative slot must link to its theorem in the formal logic layer.
    assert "controlAgreement" in html and "permissionAgreement" in html
    assert "Normative.withdrawalAgreement" in html or "withdrawalAgreement" in html
    assert "Plain English" in html and "Lean" in html
    assert "## Section 11" in md or "11. Reciprocal Terms" in md
    assert "READER.html" in landing and "DECISION.html" in landing


def test_human_friendly_coverage_uses_term_names_not_numeric_ids() -> None:
    from formal.book.reader import render_human_coverage

    compiled = build_edition(EDITIONS["rc3"], CANONICAL)
    cov = render_human_coverage(compiled)
    assert "## Executive summary" in cov
    assert "## Section-by-section summary" in cov
    assert "## Full unit ledger" in cov
    # Primary summary and ledger must show readable defined-term names, not bare numeric IDs.
    assert "Modified Covered Software" in cov
    assert "Monetization Event" in cov
    assert "Lean-verified logic" in cov
    assert "Attorney-reviewed prose" in cov
    assert "| 1.14, 11.1.modified" not in cov
