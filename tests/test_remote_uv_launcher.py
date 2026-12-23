"""RED -> GREEN tests for the tag-pinned PEP 723 remote uv launcher (#124)."""

from __future__ import annotations

import re
from pathlib import Path
from typing import cast

import pytest

from tests.test_no_bash_policy import PEP723_SCRIPTS, parse_pep723

ROOT = Path(__file__).resolve().parent.parent
LAUNCHER = ROOT / "tools/fastled_license.py"
SHORT_CLI_URL = "https://fastled.github.io/license/cli.py"


def test_remote_launcher_exists_is_registered_and_pins_tooling_tag() -> None:
    assert LAUNCHER.is_file(), f"missing PEP 723 remote launcher: {LAUNCHER}"
    assert LAUNCHER in PEP723_SCRIPTS, (
        "tools/fastled_license.py must be registered in tests/test_no_bash_policy.py PEP723_SCRIPTS"
    )
    meta = parse_pep723(LAUNCHER)
    assert meta["requires-python"] == ">=3.11"
    deps = cast(list[str], meta["dependencies"])
    assert len(deps) == 1
    dep = deps[0]
    assert re.fullmatch(
        r"fastled-license @ git\+https://github\.com/FastLED/license@tooling/v\d+\.\d+\.\d+",
        dep,
    ), f"launcher dependency must pin a tooling/vX.Y.Z tag (never v1.0.0): {dep!r}"
    assert "@v1.0.0" not in dep


def test_remote_launcher_delegates_to_fastled_license_cli() -> None:
    from tools import fastled_license as launcher

    with pytest.raises(SystemExit) as exc:
        _ = launcher.main(["--help"])
    assert exc.value.code == 0
    source = LAUNCHER.read_text(encoding="utf-8")
    assert "from fastled_license.cli import main" in source


def test_readme_documents_tag_pinned_uv_run_launcher() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert SHORT_CLI_URL in readme
    assert "check-adopter.yml@tooling/v0.2.0" in readme
    assert "uses: FastLED/license@tooling/v0.2.0" in readme
