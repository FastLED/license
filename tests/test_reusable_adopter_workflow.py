"""RED -> GREEN tests for the reusable zero-bash adopter CI workflow (#117)."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = ROOT / ".github/workflows/check-adopter.yml"


def test_reusable_adopter_workflow_exists_is_sha_pinned_and_zero_bash() -> None:
    assert WORKFLOW.is_file(), f"missing reusable workflow: {WORKFLOW}"
    text = WORKFLOW.read_text(encoding="utf-8")
    assert "workflow_call:" in text
    assert "contents: read" in text
    assert "FASTLED_LICENSE_CACHE_DIR" in text
    assert "fastled-license-cache" in text
    assert "fastled-license check" in text
    assert "uvx --from" in text

    # Every third-party action must be pinned to a 40-hex commit SHA.
    uses_lines = [
        line.strip() for line in text.splitlines() if re.match(r"^\s*-?\s*uses:\s+", line)
    ]
    assert len(uses_lines) >= 3
    sha_pin_re = re.compile(r"uses:\s+[^@\s]+@[0-9a-f]{40}\b")
    for line in uses_lines:
        assert sha_pin_re.search(line), f"unpinned action in check-adopter.yml: {line}"

    # Zero bash anywhere in the workflow.
    assert not re.search(r"shell\s*:\s*bash\b|\bbash\b|\.sh\b", text, re.IGNORECASE)


def test_readme_documents_uvx_one_command_and_reusable_workflow() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "check-adopter.yml" in readme
    assert "uvx --from" in readme
    assert "fastled-license check" in readme
