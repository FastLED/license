"""Enforce the repository no-bash policy and PEP 723 uv --script metadata."""

from __future__ import annotations

import re
import subprocess
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PEP723_SCRIPTS = (
    ROOT / "formal/cli.py",
    ROOT / "formal/scenario.py",
    ROOT / "formal/build_pages.py",
    ROOT / "formal/check.py",
    ROOT / "formal/review/check.py",
    ROOT / "formal/generate.py",
    ROOT / "formal/compile.py",
    ROOT / "formal/ci_lean.py",
    ROOT / "tools/validate_research.py",
    ROOT / "tools/check_compliance.py",
    ROOT / "tools/fastled_license.py",
)

SCAN_DOCS_AND_CODE = (
    ROOT / "AGENTS.md",
    ROOT / "README.md",
    ROOT / "formal/README.md",
    ROOT / "formal/experiments/rc4_receipt/disclosure.md",
    ROOT / "formal/review/review.md",
    ROOT / "formal/book/README.md",
    ROOT / "formal/check.py",
)

PEP723_RE = re.compile(
    r"^# /// script\n((?:#(?: .*)?\n)+?)# ///$",
    re.MULTILINE,
)


def parse_pep723(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf8")
    match = PEP723_RE.search(text)
    assert match is not None, f"{path.relative_to(ROOT)} is missing a PEP 723 '# /// script' block"
    body_lines = [
        line[2:] if line.startswith("# ") else line[1:] for line in match.group(1).splitlines()
    ]
    return tomllib.loads("\n".join(body_lines))


def test_no_shell_scripts_in_repo() -> None:
    tracked = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-files", "*.sh"],
        text=True,
    ).splitlines()
    assert tracked == [], f"Shell scripts are forbidden by policy: {tracked}"
    on_disk = [
        str(p.relative_to(ROOT))
        for p in ROOT.rglob("*.sh")
        if ".git" not in p.parts and ".venv" not in p.parts
    ]
    assert on_disk == [], f"Untracked shell scripts found: {on_disk}"


def test_no_bash_references_in_maintained_files() -> None:
    forbidden = re.compile(
        r"\b(?:bash\s+formal/|bash\s+check\.sh|formal/check\.sh|review/check\.sh)"
    )
    violations: list[str] = []
    for path in SCAN_DOCS_AND_CODE:
        text = path.read_text(encoding="utf8")
        for lineno, line in enumerate(text.splitlines(), 1):
            if forbidden.search(line):
                violations.append(f"{path.relative_to(ROOT)}:{lineno}: {line.strip()}")
    assert violations == [], "Found forbidden bash / .sh references:\n" + "\n".join(violations)


def test_workflows_contain_no_inline_bash_tooling() -> None:
    workflow_dir = ROOT / ".github/workflows"
    forbidden = re.compile(r"\b(?:bash\b|curl\b|sha256sum\b|tar\s+--zstd)")
    targets = sorted(workflow_dir.glob("*.yml"))
    root_action = ROOT / "action.yml"
    if root_action.is_file():
        targets.append(root_action)
    violations: list[str] = []
    for wf in targets:
        for lineno, line in enumerate(wf.read_text(encoding="utf8").splitlines(), 1):
            if forbidden.search(line):
                violations.append(f"{wf.relative_to(ROOT)}:{lineno}: {line.strip()}")
    assert violations == [], "Workflows must use uv run --script instead of bash:\n" + "\n".join(
        violations
    )


def test_lean_engine_scripts_have_valid_pep723_metadata() -> None:
    for script in PEP723_SCRIPTS:
        assert script.is_file(), f"Expected PEP 723 script missing: {script.relative_to(ROOT)}"
        meta = parse_pep723(script)
        assert "requires-python" in meta, f"{script.name} missing requires-python"
        assert "dependencies" in meta, f"{script.name} missing dependencies"
        assert isinstance(meta["dependencies"], list), f"{script.name} dependencies must be a list"
