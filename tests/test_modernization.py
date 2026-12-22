"""RED -> GREEN repository modernization and hygiene tests (#83)."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_no_superseded_formal_spike_directory_or_refs() -> None:
    """#84: formal/spike/ 2-clause pilot must be retired cleanly."""
    spike_dir = ROOT / "formal/spike"
    assert not spike_dir.exists(), "Superseded formal/spike/ directory still exists"

    tracked = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-files", "formal/spike"],
        text=True,
    ).splitlines()
    assert tracked == [], f"Tracked formal/spike files remain: {tracked}"

    pattern = re.compile(r"\bformal/spike\b|\bspike/(?:Clause|Permission|Cases)")
    hits: list[str] = []
    for base in (ROOT / "formal", ROOT / "pyproject.toml", ROOT / "AGENTS.md", ROOT / "README.md"):
        targets = [base] if base.is_file() else [p for p in base.rglob("*") if p.is_file()]
        for p in targets:
            if p.suffix in (".olean", ".pyc") or "__pycache__" in p.parts:
                continue
            text = p.read_text(encoding="utf8", errors="ignore")
            for lineno, line in enumerate(text.splitlines(), 1):
                if pattern.search(line):
                    hits.append(f"{p.relative_to(ROOT)}:{lineno}: {line.strip()}")
    assert hits == [], "Stale formal/spike references found:\n" + "\n".join(hits)


def test_verification_bakeoff_archived_and_decoupled() -> None:
    """#85: 177-file verification/ bakeoff must be archived via tag and decoupled from formal/."""
    ver_dir = ROOT / "verification"
    assert not ver_dir.exists(), "Archived verification/ directory still exists on main"

    tracked = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-files", "verification"],
        text=True,
    ).splitlines()
    assert tracked == [], f"Tracked verification/ files remain: {len(tracked)}"

    check_src = (ROOT / "formal/check.py").read_text(encoding="utf8")
    assert "verification/" not in check_src, "formal/check.py still references verification/"

    prov = (ROOT / "PROVENANCE.md").read_text(encoding="utf8")
    assert "archive/language-bakeoff-2026" in prov
    assert "0acc96c6f9225e4f560e5304898c5b751fc371eb" in prov


def test_unified_cli_declarative_rc4_overlays_and_isolated_receipt_experiment() -> None:
    """#86: unified uv --script CLI, declarative rc4-draft overlays, isolated rc4_receipt."""
    assert (ROOT / "formal/cli.py").is_file(), "Unified PEP 723 CLI formal/cli.py missing"

    # Hardcoded RC4_POLISH_OVERRIDES dict must not live in Python source.
    editions_src = (ROOT / "formal/book/editions.py").read_text(encoding="utf8")
    assert "RC4_POLISH_OVERRIDES" not in editions_src, (
        "Hardcoded RC4_POLISH_OVERRIDES still in formal/book/editions.py"
    )
    overlay = ROOT / "formal/book/editions/rc4-draft/overrides.md"
    assert overlay.is_file(), f"Declarative overlay missing: {overlay}"

    # Experimental RC4 receipt pilot isolated cleanly under formal/experiments/rc4_receipt/.
    exp_dir = ROOT / "formal/experiments/rc4_receipt"
    for name in (
        "Receipt.lean",
        "Receipts.lean",
        "drill.py",
        "disclosure.md",
        "disclosure.smt2",
        "disclosure.txt",
        "receipt.json",
    ):
        assert (exp_dir / name).is_file(), f"Missing isolated receipt file: {exp_dir / name}"
    for legacy in (
        "formal/Receipt.lean",
        "formal/drill.py",
        "formal/disclosure.md",
        "formal/review/disclosure.smt2",
        "formal/review/disclosure.txt",
        "formal/tests/Receipts.lean",
        "formal/tests/receipt.json",
    ):
        assert not (ROOT / legacy).exists(), f"Legacy receipt path still present: {legacy}"


def test_no_symlinks_no_root_legacy_files_and_single_audit_and_coverage() -> None:
    """#87: zero tracked symlinks, relocated legacy MIT files, single audit & coverage docs."""
    ls_stage = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-files", "-s"],
        text=True,
    ).splitlines()
    symlinks = [line for line in ls_stage if line.startswith("120000 ")]
    assert symlinks == [], f"Tracked symlinks are forbidden: {symlinks}"
    assert not (ROOT / "CLAUDE.md").exists(), "Legacy CLAUDE.md symlink still present"

    # Root must not carry FastLED-specific *-LEGACY* files.
    root_legacy = [p.name for p in ROOT.iterdir() if "LEGACY" in p.name]
    assert root_legacy == [], f"Root legacy migration files must be relocated: {root_legacy}"
    assert (ROOT / "examples/fastled-migration/LICENSE-MIT-LEGACY").is_file()
    assert (ROOT / "examples/fastled-migration/NOTICE-TEMPLATE-MIT-LEGACY.txt").is_file()

    # Single canonical audit log and single authoritative coverage map.
    assert not (ROOT / "formal/book/AUDIT.md").exists(), "Superseded AUDIT.md still present"
    assert (ROOT / "formal/book/AI-AUDIT.md").is_file()
    assert not (ROOT / "formal/coverage.md").exists(), "Duplicate formal/coverage.md still present"
    assert (ROOT / "generated/COVERAGE.md").is_file()


def test_generated_drops_duplicate_license_and_html_blobs_and_pages_builds_in_ci() -> None:
    """#88: no duplicate generated/LICENSE or checked-in HTML blobs; pages.yml builds via uv."""
    for removed in (
        "generated/LICENSE",
        "generated/READER.html",
        "generated/READER.md",
        "generated/DECISION.html",
        "generated/index.html",
    ):
        assert not (ROOT / removed).exists(), f"Redundant generated artifact tracked: {removed}"

    for kept in (
        "generated/COMPILED-LEGALESE.md",
        "generated/COVERAGE.md",
        "generated/QUICKSTART.md",
        "generated/REVIEW-PACKET.md",
        "generated/rc4-draft/LICENSE",
        "generated/rc4-draft/QUICKSTART.md",
        "generated/rc4-draft/DIFF-FROM-RC3.md",
        "generated/rc4-draft/READABILITY.md",
    ):
        assert (ROOT / kept).is_file(), f"Required Markdown review artifact missing: {kept}"

    pages_wf = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf8")
    assert "uv run --script" in pages_wf, "pages.yml must build static site via uv run --script"
    assert (ROOT / "formal/build_pages.py").is_file(), "formal/build_pages.py missing"


def test_research_organized_under_docs_and_all_review_packet_links_valid() -> None:
    """#89: paralegal-research/ organized under docs/research/ with all PR-xxxx links verified."""
    assert not (ROOT / "paralegal-research").exists(), (
        "Legacy top-level paralegal-research/ should be organized under docs/research/"
    )
    assert (ROOT / "docs/research/INDEX.md").is_file()
    assert (ROOT / "docs/research/README.md").is_file()

    packet_path = ROOT / "generated/REVIEW-PACKET.md"
    packet = packet_path.read_text(encoding="utf8")
    pr_links = re.findall(r"\[(PR-\d{4})\]\(([^)]+)\)", packet)
    assert len(pr_links) >= 16, f"Expected PR-xxxx links in REVIEW-PACKET.md, got {len(pr_links)}"
    broken = [
        f"{code} -> {target}"
        for code, target in pr_links
        if not (packet_path.parent / target).resolve().exists()
    ]
    assert broken == [], f"Broken PR-xxxx research links in REVIEW-PACKET.md: {broken}"
