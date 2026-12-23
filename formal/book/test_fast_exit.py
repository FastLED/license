"""RED -> GREEN tests for Lean-proved LICENSE-FAST.txt and Pages /fast.txt + /llms.txt (#104)."""

from __future__ import annotations

from pathlib import Path

from formal.book.editions import EDITIONS, build_edition
from formal.build_pages import build_site
from formal.lang.lean_backend import to_slots
from formal.lang.parser import parse_file
from formal.scenario import strip_lean_comments

ROOT = Path(__file__).resolve().parent.parent.parent


def test_fast_exit_lean_proof_and_rendered_artifacts(tmp_path: Path) -> None:
    from formal.book.fast_exit import (
        TOKEN_BUDGET_MAX,
        estimate_tokens,
        render_fast_exit,
        render_llms_txt,
    )

    lean_proof = ROOT / "formal/book/FastExit.lean"
    assert lean_proof.is_file(), "Missing Lean equivalence proof formal/book/FastExit.lean"
    lean_src = strip_lean_comments(lean_proof.read_text(encoding="utf8"))
    assert "theorem fastExit_eq_walk" in lean_src
    assert "sorry" not in lean_src and "axiom " not in lean_src

    rules = to_slots(parse_file(ROOT / "formal/lang/rc3.flaw"))
    rc3 = build_edition(EDITIONS["rc3"], rules)
    rc4 = build_edition(EDITIONS["rc4-draft"], rules)

    rc3_fast = render_fast_exit(rc3)
    rc4_fast = render_fast_exit(rc4)

    # Strict token budget ceiling (<= 220 tokens)
    tok_rc3 = estimate_tokens(rc3_fast)
    tok_rc4 = estimate_tokens(rc4_fast)
    assert tok_rc3 <= TOKEN_BUDGET_MAX, f"RC3 LICENSE-FAST.txt too large: {tok_rc3} tokens"
    assert tok_rc4 <= TOKEN_BUDGET_MAX, f"RC4 LICENSE-FAST.txt too large: {tok_rc4} tokens"

    # Required legal, soundness, and agent-safety invariants
    for marker in (
        "Non-binding",
        "LICENSE controls",
        "§10.1",
        "§11.2",
        "§§3.1–3.2",
        "§11.7(a)",
        "§11.1",
        ".compliance/",
        "HALT",
        "NEVER auto-publish",
        "NEVER create or edit",
    ):
        assert marker in rc3_fast, f"Missing required clause/guard {marker!r} in LICENSE-FAST.txt"

    # Root template + generated artifacts match byte-for-byte
    assert (ROOT / "LICENSE-FAST.txt").read_text(encoding="utf8") == rc3_fast
    assert (ROOT / "generated/LICENSE-FAST.txt").read_text(encoding="utf8") == rc3_fast
    assert (ROOT / "generated/rc4-draft/LICENSE-FAST.txt").read_text(encoding="utf8") == rc4_fast

    # GitHub Pages bundle publishes versioned /v1.0-rc3/fast.txt + /fast.txt + /llms.txt
    build_site(tmp_path)
    assert (tmp_path / "v1.0-rc3/fast.txt").read_text(encoding="utf8") == rc3_fast
    assert (tmp_path / "v1.0-rc3/LICENSE").read_text(encoding="utf8") == rc3.text
    assert (tmp_path / "v1.0-rc3/QUICKSTART.md").is_file()
    assert (tmp_path / "fast.txt").read_text(encoding="utf8") == rc3_fast
    assert (tmp_path / "llms.txt").read_text(encoding="utf8") == render_llms_txt()
    assert "v1.0-rc3/fast.txt" in (tmp_path / "llms.txt").read_text(encoding="utf8")
