"""RED -> GREEN tests for short Pages cli.py, root action.yml, and check-adopter.yml (#130)."""

from __future__ import annotations

import re
from pathlib import Path

from formal.build_pages import build_site

ROOT = Path(__file__).resolve().parent.parent
ACTION_YML = ROOT / "action.yml"
CHECK_ADOPTER_YML = ROOT / ".github/workflows/check-adopter.yml"
LAUNCHER = ROOT / "tools/fastled_license.py"


def test_build_pages_emits_cli_py_matching_tools_fastled_license(tmp_path: Path) -> None:
    """GitHub Pages static bundle must publish cli.py verbatim from tools/fastled_license.py."""
    _ = build_site(tmp_path)
    cli_py = tmp_path / "cli.py"
    assert cli_py.is_file(), "formal/build_pages.py must emit cli.py"
    assert cli_py.read_text(encoding="utf-8") == LAUNCHER.read_text(encoding="utf-8")
    assert "@tooling/v0.2.0" in cli_py.read_text(encoding="utf-8")
    assert "@v1.0.0" not in cli_py.read_text(encoding="utf-8")


def test_root_composite_action_yml_is_sha_pinned_cached_and_zero_bash() -> None:
    """Root action.yml enables 1-line `- uses: FastLED/license@tooling/v0.2.0` adoption."""
    assert ACTION_YML.is_file(), "missing root action.yml composite GitHub Action"
    text = ACTION_YML.read_text(encoding="utf-8")
    assert "using: composite" in text
    assert "tooling/v0.2.0" in text
    assert "FASTLED_LICENSE_CACHE_DIR" in text
    assert "fastled-license-cache" in text
    assert "fastled-license check" in text
    assert "uvx --from" in text

    uses_lines = [
        line.strip() for line in text.splitlines() if re.match(r"^\s*-?\s*uses:\s+", line)
    ]
    assert len(uses_lines) >= 2
    sha_pin_re = re.compile(r"uses:\s+[^@\s]+@[0-9a-f]{40}\b")
    for line in uses_lines:
        assert sha_pin_re.search(line), f"unpinned action in action.yml: {line}"

    assert not re.search(r"shell\s*:\s*bash\b|\bbash\b|\.sh\b", text, re.IGNORECASE)


def test_check_adopter_workflow_defaults_v020_supports_all_os_and_uses_external_cache() -> None:
    """Reusable workflow supports 7-line single-OS and 9-line all-os zero-config callers."""
    text = CHECK_ADOPTER_YML.read_text(encoding="utf-8")
    assert "default: tooling/v0.2.0" in text
    assert "all-os:" in text
    assert "ubuntu-latest" in text and "macos-latest" in text and "windows-latest" in text
    assert "FASTLED_LICENSE_CACHE_DIR" in text
    assert "fastled-license-cache" in text
    assert ".cache/license-headers" not in text
    assert not re.search(r"shell\s*:\s*bash\b|\bbash\b|\.sh\b", text, re.IGNORECASE)
