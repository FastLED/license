"""RED -> GREEN simplicity-budget guard for the orphan example/adopter branch (#118)."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
MIT_REQUIRED_PHRASE = "The above copyright notice and this permission notice shall be included in"


def _exemplar_ref() -> str | None:
    for ref in ("example/adopter", "origin/example/adopter"):
        proc = subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "--verify", "--quiet", ref],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode == 0:
            return ref
    return None


def _git_show_bytes(ref: str, path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(ROOT), "show", f"{ref}:{path}"])


def test_example_adopter_meets_irreducible_simplicity_budget() -> None:
    ref = _exemplar_ref()
    if ref is None:
        pytest.skip("example/adopter branch ref not present in shallow checkout")

    files = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", ref],
        text=True,
    ).splitlines()

    py_files = [path for path in files if path.endswith(".py")]
    sh_files = [path for path in files if path.endswith(".sh")]
    assert py_files == [], f"example/adopter must vendor 0 Python files, found: {py_files}"
    assert sh_files == [], f"example/adopter must contain 0 shell scripts, found: {sh_files}"
    assert len(files) <= 14, (
        f"example/adopter exceeds 14-file simplicity budget ({len(files)}): {files}"
    )

    policy_text = _git_show_bytes(ref, "header-policy.toml").decode("utf-8")
    non_empty_policy = [
        line
        for line in policy_text.splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    assert len(non_empty_policy) <= 10, (
        f"header-policy.toml exceeds 10 non-empty lines ({len(non_empty_policy)})"
    )
    assert 'edition = "1.0-rc3"' in policy_text

    readme_text = _git_show_bytes(ref, "README.md").decode("utf-8")
    readme_lines = readme_text.splitlines()
    assert len(readme_lines) <= 32, (
        f"example/adopter README.md exceeds 32 lines ({len(readme_lines)})"
    )
    assert "tooling/v0.1.0/tools/fastled_license.py" in readme_text

    for legal_file in ("LICENSE", "LICENSE-AI-AGENT-INSTRUCTIONS.md", "LICENSE-FAST.txt"):
        assert _git_show_bytes(ref, legal_file) == (ROOT / legal_file).read_bytes()

    assert "eol=lf" in _git_show_bytes(ref, ".gitattributes").decode("utf-8")
    assert MIT_REQUIRED_PHRASE in _git_show_bytes(ref, "src/third_party/crc8.h").decode("utf-8")

    workflows = [path for path in files if path.startswith(".github/workflows/")]
    assert workflows, "example/adopter must include a CI workflow"
    for wf in workflows:
        wf_text = _git_show_bytes(ref, wf).decode("utf-8")
        wf_lines = wf_text.splitlines()
        assert len(wf_lines) <= 25, f"{wf} exceeds 25-line simplicity budget ({len(wf_lines)})"
        assert not re.search(r"shell\s*:\s*bash\b|\bbash\b|\.sh\b", wf_text, re.IGNORECASE)
        assert "@tooling/v" in wf_text
        assert "fastled-license" in wf_text or "check-adopter.yml" in wf_text
