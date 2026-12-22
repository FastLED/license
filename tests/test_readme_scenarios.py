"""Validate README Lean 4 scenario examples and the `formal/cli.py check-scenario` CLI."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import pytest

from formal.scenario import check_scenario_source, find_lean, strip_lean_comments

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
COMMON_SCENARIOS = ROOT / "formal/examples/CommonScenarios.lean"
FALSE_CLAIM = ROOT / "formal/examples/FalseComplianceClaim.lean"

LEAN_BLOCK_RE = re.compile(r"```lean\n(.*?)\n```", re.DOTALL)


def _has_lean() -> bool:
    try:
        find_lean()
        return True
    except RuntimeError:
        return False


def test_readme_documents_lean_scenarios_and_cli_commands() -> None:
    text = README.read_text(encoding="utf8")
    assert "formal/examples/CommonScenarios.lean" in text
    assert "formal/examples/FalseComplianceClaim.lean" in text
    assert (
        "uv run --script formal/cli.py check-scenario formal/examples/CommonScenarios.lean"
        in text
    )
    assert (
        "uv run --script formal/cli.py check-scenario formal/examples/FalseComplianceClaim.lean"
        in text
    )
    blocks = LEAN_BLOCK_RE.findall(text)
    assert len(blocks) == 2, f"Expected 2 Lean code blocks in README.md, found {len(blocks)}"
    assert "scenario1_unchanged_commercial_is_clear" in blocks[0]
    assert "scenario4_private_commercial_sale_is_violation" in blocks[0]
    assert "false_claim_private_sale_is_compliant" in blocks[1]


def test_scenario_checker_rejects_sorry_admit_axiom_and_native_decide() -> None:
    for token in ("sorry", "admit", "axiom", "native_decide"):
        src = f"import Reciprocity\ntheorem cheat : True := by {token}\n"
        rc, _, err = check_scenario_source(src, f"cheat-{token}.lean")
        assert rc == 1
        assert token in err

    # Comments mentioning sorry/axiom are stripped and never trigger false positives.
    cleaned = strip_lean_comments(
        "-- 0 sorry, 0 axiom\n/- admit native_decide -/\ntheorem ok : True := trivial\n"
    )
    assert "sorry" not in cleaned
    assert "admit" not in cleaned
    assert "theorem ok" in cleaned


@pytest.mark.skipif(not _has_lean(), reason="Lean 4.29.1 not installed on this runner")
def test_cli_check_scenario_common_and_false_claim() -> None:
    res_ok = subprocess.run(
        [sys.executable, str(ROOT / "formal/cli.py"), "check-scenario", str(COMMON_SCENARIOS)],
        cwd=ROOT,
        text=True,
        capture_output=True,
        timeout=120,
    )
    assert res_ok.returncode == 0, res_ok.stdout + res_ok.stderr
    assert "RC3.Verdict.clear" in res_ok.stdout
    assert "RC3.Verdict.violation" in res_ok.stdout
    assert "RC3.Advice.escalate" in res_ok.stdout
    assert "PASS" in res_ok.stdout

    res_fail = subprocess.run(
        [sys.executable, str(ROOT / "formal/cli.py"), "check-scenario", str(FALSE_CLAIM)],
        cwd=ROOT,
        text=True,
        capture_output=True,
        timeout=120,
    )
    assert res_fail.returncode == 1
    assert "is false" in res_fail.stdout

    res_expected_fail = subprocess.run(
        [
            sys.executable,
            str(ROOT / "formal/cli.py"),
            "check-scenario",
            str(FALSE_CLAIM),
            "--expect-fail",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        timeout=120,
    )
    assert res_expected_fail.returncode == 0, res_expected_fail.stdout + res_expected_fail.stderr
    assert "rejected false claim as expected" in res_expected_fail.stdout


@pytest.mark.skipif(not _has_lean(), reason="Lean 4.29.1 not installed on this runner")
def test_readme_lean_code_blocks_compile_and_refute_directly() -> None:
    blocks = LEAN_BLOCK_RE.findall(README.read_text(encoding="utf8"))
    assert len(blocks) == 2

    # Block 1: all 7 common scenarios compile and prove compliance/violation cleanly.
    rc1, out1, err1 = check_scenario_source(blocks[0], "README.md#common-scenarios")
    assert rc1 == 0, f"{out1}\n{err1}"

    # Block 2: false compliance claim is refuted by Lean 4 (`is false`).
    rc2, out2, err2 = check_scenario_source(blocks[1], "README.md#false-claim", expect_fail=True)
    assert rc2 == 0, f"{out2}\n{err2}"
    assert "is false" in out2

    # Stdin one-liner from README.md compiles cleanly via `-`.
    stdin_snippet = (
        "import Reciprocity\n"
        "open RC3\n"
        "example : assess { version := 7, work := .modified, "
        "events := [{ version := 7, day := 10, activity := .exempt }], reports := [] } "
        "= .clear := by decide\n"
    )
    res_stdin = subprocess.run(
        [sys.executable, str(ROOT / "formal/cli.py"), "check-scenario", "-"],
        cwd=ROOT,
        input=stdin_snippet,
        text=True,
        capture_output=True,
        timeout=120,
    )
    assert res_stdin.returncode == 0, res_stdin.stdout + res_stdin.stderr
