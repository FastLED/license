"""RED -> GREEN accuracy and governance tests for docs/research/ (#19-#24, #26-#27)."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESEARCH = ROOT / "docs/research"


def test_issue_20_license_text_corrections_in_comparison_corpus() -> None:
    """#20: RPL-1.5, OSL-3.0, CERN-OHL-S-2.0, and MPL-2.0 operative-text accuracy."""
    rpl = (RESEARCH / "authorities/licenses/reciprocal-public-license-v1-5.md").read_text(
        encoding="utf8"
    )
    assert "6.1" in rpl and "one month" in rpl.lower()
    assert "12.1" in rpl and "awareness" in rpl.lower()
    assert "12.2" in rpl
    assert "13.8" in rpl and "Colorado" in rpl and "Adams County" in rpl
    assert "San Francisco" not in rpl and "California" not in rpl

    osl = (RESEARCH / "authorities/licenses/open-software-license-v3.md").read_text(
        encoding="utf8"
    )
    assert "section 11" in osl.lower() or "s. 11" in osl.lower()
    assert "resides or primarily" in osl.lower() or "principal place of business" in osl.lower()
    assert "no forum/law clause" not in osl.lower()

    cern = (RESEARCH / "authorities/licenses/cern-ohl-s-v2.md").read_text(encoding="utf8")
    assert "8.4" in cern and "8.5" in cern
    assert "30-day" in cern or "30 day" in cern
    assert "open-hardware" in cern.lower() or "open hardware" in cern.lower()
    assert "or general cure/reinstatement provision" not in cern.lower()

    pr0002 = (
        RESEARCH / "matters/license-comparison/copyleft-source-availability-license-landscape.md"
    ).read_text(encoding="utf8")
    assert "Colorado" in pr0002 and "Adams County" in pr0002
    assert "California/San Francisco" not in pr0002
    assert "one month" in pr0002.lower()
    assert "8.4" in pr0002 and "8.5" in pr0002

    pr0011 = (
        RESEARCH / "matters/remedies/termination-notice-cure-reinstatement-and-past-liability.md"
    ).read_text(encoding="utf8")
    assert "5.1" in pr0011
    assert "MPL 2.0 section 8 instead gives" not in pr0011
    assert "notice/cure under §8" not in pr0011

    mpl = (RESEARCH / "authorities/licenses/mozilla-public-license-v2.md").read_text(
        encoding="utf8"
    )
    assert "5.1" in mpl


def test_issue_21_us_case_source_and_posture_corrections() -> None:
    """#21: Artifex v. Hancom, Neo4j v. PureThink, and SFC v. Vizio posture/source alignment."""
    artifex = (RESEARCH / "authorities/cases/artifex-v-hancom.md").read_text(encoding="utf8")
    assert "2017-09-12" in artifex
    assert "procedural_posture: summary-judgment" in artifex
    assert "Doc. 54" in artifex and "Doc. 32" in artifex and "2017-04-25" in artifex

    pr0001 = (
        RESEARCH / "matters/remedies/agpl-noncompliance-judicial-remedies.md"
    ).read_text(encoding="utf8")
    assert "Doc. 32" in pr0001 and "Doc. 54" in pr0001

    pr0013 = (
        RESEARCH / "matters/remedies/damages-profits-fees-and-commercial-license-valuation.md"
    ).read_text(encoding="utf8")
    assert "Doc. 32" in pr0013 and "Doc. 54" in pr0013

    neo4j_70 = (
        RESEARCH / "authorities/cases/neo4j-v-purethink-liability-ruling.md"
    ).read_text(encoding="utf8")
    assert "2020-05-21" in neo4j_70
    assert "Rule 12(c)" in neo4j_70
    assert "2020-08-24" not in neo4j_70

    neo4j_9th = (
        RESEARCH / "authorities/cases/neo4j-v-purethink-ninth-circuit.md"
    ).read_text(encoding="utf8")
    assert "preliminary injunction" in neo4j_9th.lower()
    assert "Doc. 118" in neo4j_9th

    pr0003 = (
        RESEARCH / "matters/case-census/us-open-source-license-enforcement-census.md"
    ).read_text(encoding="utf8")
    assert "affirmed permanent injunction" not in pr0003.lower()
    assert "granting permanent injunction" not in pr0003.lower()
    assert "preliminary injunction" in pr0003.lower()
    assert "Doc. 118" in pr0003

    vizio = (RESEARCH / "authorities/cases/sfc-v-vizio.md").read_text(encoding="utf8")
    for marker in ("2021-10-19", "2023-12-29", "2024", "2025", "nonfinal", "reinstall"):
        assert marker in vizio.lower() or marker in vizio, f"Missing {marker!r} in AUTH-0005"

    pr0009 = (
        RESEARCH / "matters/scope/covered-work-derivative-linking-and-source-scope.md"
    ).read_text(encoding="utf8")
    assert "SFC v. Vizio" in pr0009 and "reinstall" in pr0009.lower()
    assert "AUTH-0005" in pr0009
