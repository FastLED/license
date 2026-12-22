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


def test_issue_22_operational_stale_source_freshness() -> None:
    """#22: Freshness classes, due dates, index surfacing, and abstention/recheck logic."""
    from datetime import date

    from tools.validate_research import (
        assess_freshness,
        load_authorities,
        load_matters,
        validate_corpus,
    )

    taxonomy = (RESEARCH / "TAXONOMY.md").read_text(encoding="utf8")
    for token in ("freshness_class", "review_due", "pending_docket", "pending-docket"):
        assert token in taxonomy

    guide = (RESEARCH / "ANSWERING-GUIDE.md").read_text(encoding="utf8")
    assert "review_due" in guide and "pending_docket" in guide

    matter_tpl = (RESEARCH / "templates/MATTER.md").read_text(encoding="utf8")
    auth_tpl = (RESEARCH / "templates/AUTHORITY.md").read_text(encoding="utf8")
    for tpl in (matter_tpl, auth_tpl):
        assert "freshness_class:" in tpl
        assert "review_due:" in tpl
        assert "pending_docket:" in tpl

    matters = load_matters(RESEARCH)
    authorities = load_authorities(RESEARCH)
    assert len(matters) == 20
    assert len(authorities) == 102

    # Pending docket forces qualified answer and current-source check even before review_due.
    vizio = authorities["AUTH-0005"]
    assert vizio.frontmatter.get("pending_docket") is True
    vizio_status = assess_freshness(vizio.frontmatter, as_of=date(2026, 12, 22))
    assert vizio_status.qualified_answer_required is True
    assert vizio_status.current_source_check_required is True

    # Overdue record forces qualified answer and current-source check.
    overdue = {
        "freshness_class": "statute-or-rule",
        "last_verified": "2024-01-01",
        "review_due": "2025-01-01",
        "pending_docket": False,
    }
    overdue_status = assess_freshness(overdue, as_of=date(2026, 12, 22))
    assert overdue_status.is_overdue is True
    assert overdue_status.qualified_answer_required is True
    assert overdue_status.current_source_check_required is True

    # Unknown/recheck-required record forces qualified answer and current-source check.
    unknown = {
        "freshness_class": "recheck-required",
        "last_verified": "2026-08-25",
        "review_due": "recheck-required",
        "pending_docket": False,
    }
    unknown_status = assess_freshness(unknown, as_of=date(2026, 12, 22))
    assert unknown_status.qualified_answer_required is True
    assert unknown_status.current_source_check_required is True

    # Canonical indexes surface review_due / freshness state.
    matter_index = (RESEARCH / "INDEX.md").read_text(encoding="utf8")
    auth_index = (RESEARCH / "authorities/INDEX.md").read_text(encoding="utf8")
    assert "Review due" in matter_index
    assert "Review due" in auth_index

    # Legal-review status remains strictly separate from freshness across all 20 matters.
    for mid, rec in matters.items():
        assert rec.frontmatter.get("legal_review") == "pending", f"{mid} altered legal_review"

    errors = validate_corpus(RESEARCH)
    assert errors == [], "\n".join(errors)


def test_issue_23_matter_schema_doctrine_remedy_time_routing() -> None:
    """#23: Matter templates/records align with doctrines, remedies, time_scope + strict routing."""
    from tools.validate_research import (
        load_matters,
        match_matter_route,
        validate_matter_record,
    )

    tpl = (RESEARCH / "templates/MATTER.md").read_text(encoding="utf8")
    for field in ("doctrines:", "remedies:", "time_scope:"):
        assert field in tpl

    matters = load_matters(RESEARCH)
    assert len(matters) == 20

    # All six distinct remedy categories must be independently retrievable across the corpus.
    all_remedies: set[str] = set()
    for rec in matters.values():
        remedies = rec.frontmatter.get("remedies")
        assert isinstance(remedies, list) and len(remedies) >= 1
        all_remedies.update(str(r) for r in remedies)
    for required_remedy in (
        "prohibitory-injunction",
        "mandatory-injunction",
        "specific-performance",
        "discovery-production",
        "settlement-only",
        "post-judgment-enforcement",
    ):
        assert required_remedy in all_remedies, f"Remedy not retrievable: {required_remedy}"

    # Validator rejects unknown doctrine/remedy or incompatible none-threshold + substantive remedy.
    bad_matter = dict(matters["PR-0001"].frontmatter)
    bad_matter["remedies"] = ["none-threshold", "prohibitory-injunction"]
    bad_errors = validate_matter_record(matters["PR-0001"].path, bad_matter)
    assert any("none-threshold" in e for e in bad_errors)

    # Routing refuses exact match when remedy, jurisdiction, license, actor, conduct, or time differ
    pr0001 = matters["PR-0001"]
    assert match_matter_route(
        pr0001,
        jurisdiction="US-federal",
        license_name="GNU Affero General Public License version 3",
        remedy="prohibitory-injunction",
        actor="copyright-owner",
        conduct="distribute",
        as_of="2026-08-25",
    ).exact_match
    assert not match_matter_route(
        pr0001,
        jurisdiction="Germany",
        license_name="GNU Affero General Public License version 3",
        remedy="prohibitory-injunction",
        actor="copyright-owner",
        conduct="distribute",
        as_of="2026-08-25",
    ).exact_match
    assert not match_matter_route(
        pr0001,
        jurisdiction="US-federal",
        license_name="Mozilla Public License 2.0",
        remedy="prohibitory-injunction",
        actor="copyright-owner",
        conduct="distribute",
        as_of="2026-08-25",
    ).exact_match
    assert not match_matter_route(
        pr0001,
        jurisdiction="US-federal",
        license_name="GNU Affero General Public License version 3",
        remedy="discovery-production",
        actor="copyright-owner",
        conduct="distribute",
        as_of="2026-08-25",
    ).exact_match
    assert not match_matter_route(
        pr0001,
        jurisdiction="US-federal",
        license_name="GNU Affero General Public License version 3",
        remedy="prohibitory-injunction",
        actor="copyright-owner",
        conduct="distribute",
        as_of="2027-06-01",
    ).exact_match


def test_issue_24_machine_checkable_proposition_treatment() -> None:
    """#24: Structured propositions on high-risk cards and retrieval overstatement guard."""
    from tools.validate_research import (
        HIGH_RISK_POSTURES,
        load_authorities,
        retrieve_judicial_remedy_holdings,
        validate_authority_record,
    )

    tpl = (RESEARCH / "templates/AUTHORITY.md").read_text(encoding="utf8")
    assert "propositions:" in tpl and "treatment:" in tpl and "pinpoint:" in tpl

    authorities = load_authorities(RESEARCH)
    high_risk_ids = [
        aid
        for aid, rec in sorted(authorities.items())
        if rec.frontmatter.get("authority_type") == "settlement"
        or rec.frontmatter.get("procedural_posture") in HIGH_RISK_POSTURES
        or "pending" in str(rec.frontmatter.get("authority_status", "")).lower()
    ]
    assert len(high_risk_ids) >= 12
    for aid in high_risk_ids:
        props = authorities[aid].frontmatter.get("propositions")
        assert isinstance(props, list) and len(props) >= 1, f"{aid} missing propositions"

    # Validator rejects unknown treatment or missing pinpoint on high-risk card.
    bad = dict(authorities["AUTH-0005"].frontmatter)
    bad["propositions"] = [
        {
            "id": "P1",
            "treatment": "made-up-treatment",
            "text": "Source required",
            "pinpoint": "",
            "jurisdiction": "California-state-court",
            "limit": "none",
        }
    ]
    bad_errors = validate_authority_record(authorities["AUTH-0005"].path, bad)
    assert any("treatment" in e for e in bad_errors)
    assert any("pinpoint" in e for e in bad_errors)

    # Retrieval guard for "can a court order source publication?" never promotes
    # requested-relief, party-allegation, or settlement-term into holding/awarded-relief.
    holdings = retrieve_judicial_remedy_holdings(authorities, topic="source-disclosure")
    for item in holdings:
        assert item.treatment in {"holding", "awarded-relief"}
        assert item.authority_id not in {
            "AUTH-0005",
            "AUTH-0008",
            "AUTH-0043",
            "AUTH-0044",
            "AUTH-0045",
            "AUTH-0046",
        }


def test_issue_26_matter_links_and_integration_state() -> None:
    """#26: No contradictory COVERAGE.md integration state; 100% reciprocal related_matter_ids."""
    from tools.validate_research import load_matters, validate_corpus

    coverage = (RESEARCH / "COVERAGE.md").read_text(encoding="utf8")
    assert "pending integration" not in coverage.lower()

    agents_doc = (RESEARCH / "AGENTS.md").read_text(encoding="utf8")
    assert "reciprocal" in agents_doc.lower() and "directed" in agents_doc.lower()

    matters = load_matters(RESEARCH)
    pr0001_rel = matters["PR-0001"].frontmatter.get("related_matter_ids")
    assert isinstance(pr0001_rel, list) and len(pr0001_rel) >= 10
    for mid, rec in matters.items():
        rels = rec.frontmatter.get("related_matter_ids", [])
        assert isinstance(rels, list)
        for target in rels:
            assert target in matters, f"{mid} links to missing matter {target}"
            target_rels = matters[str(target)].frontmatter.get("related_matter_ids", [])
            assert isinstance(target_rels, list)
            assert mid in target_rels, f"Asymmetric related_matter_ids edge: {mid} -> {target}"

    assert validate_corpus(RESEARCH) == []

    # Negative tests (#26): validator catches asymmetric links, missing targets,
    # unindexed records, and contradictory COVERAGE.md integration state.
    import shutil
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        copy_dir = Path(tmp) / "research"
        shutil.copytree(RESEARCH, copy_dir)
        cov = copy_dir / "COVERAGE.md"
        cov.write_text(
            cov.read_text(encoding="utf8")
            + "\nThe separate case-gap audit lane is pending integration.\n",
            encoding="utf8",
        )
        m1 = copy_dir / "matters/remedies/agpl-noncompliance-judicial-remedies.md"
        m1.write_text(
            m1.read_text(encoding="utf8").replace("  - PR-0002\n", "  - PR-9999\n"),
            encoding="utf8",
        )
        neg_errors = validate_corpus(copy_dir)
        assert any("contradictory integration state" in e for e in neg_errors)
        assert any("asymmetric related_matter_ids" in e for e in neg_errors)
        assert any("missing related_matter_ids target (PR-9999)" in e for e in neg_errors)


def test_issue_27_non_case_legal_effect_vs_precedential_weight() -> None:
    """#27: Non-case cards use not-applicable weight + separate controlled legal_effect."""
    from tools.validate_research import (
        load_authorities,
        rank_authorities_by_layer,
        validate_authority_record,
    )

    authorities = load_authorities(RESEARCH)
    eight_ids = (
        "AUTH-0070",
        "AUTH-0071",
        "AUTH-0090",
        "AUTH-0093",
        "AUTH-0110",
        "AUTH-0111",
        "AUTH-0112",
        "AUTH-0113",
    )
    for aid in eight_ids:
        fm = authorities[aid].frontmatter
        assert fm.get("precedential_weight") == "not-applicable", f"{aid} must be not-applicable"
        assert fm.get("legal_effect") in {
            "operative-statute",
            "court-rule",
            "official-guidance",
            "technical-standard",
        }, f"{aid} has invalid legal_effect={fm.get('legal_effect')!r}"

    # Validator rejects non-case cards carrying case-style precedential_weight.
    bad_statute = dict(authorities["AUTH-0070"].frontmatter)
    bad_statute["precedential_weight"] = "binding"
    errors = validate_authority_record(authorities["AUTH-0070"].path, bad_statute)
    assert any("precedential_weight" in e for e in errors)

    # Settlement exception remains valid and consistent.
    assert authorities["AUTH-0008"].frontmatter.get("precedential_weight") == "none-settlement"
    assert authorities["AUTH-0008"].frontmatter.get("legal_effect") == "settlement-record"

    # Retrieval ranking keeps statutes/rules, licenses, judicial precedent, and guidance distinct.
    ranked = rank_authorities_by_layer(
        [
            authorities["AUTH-0113"],  # official-guidance
            authorities["AUTH-0001"],  # judicial case
            authorities["AUTH-0007"],  # license text
            authorities["AUTH-0070"],  # operative statute
            authorities["AUTH-0093"],  # court rule
        ]
    )
    assert [c.id for c in ranked["operative_law"]] == ["AUTH-0070", "AUTH-0093"]
    assert [c.id for c in ranked["license_text"]] == ["AUTH-0007"]
    assert [c.id for c in ranked["judicial_authority"]] == ["AUTH-0001"]
    assert [c.id for c in ranked["guidance_and_non_adjudicated"]] == ["AUTH-0113"]
