"""RED -> GREEN tests for the zero-vendor uvx fastled-license CLI package (#114)."""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path
from typing import cast

ROOT = Path(__file__).resolve().parent.parent


def test_bundled_assets_match_root_files_and_edition_digests() -> None:
    from fastled_license.assets import (
        DEFAULT_EDITION,
        EDITIONS,
        AssetName,
        read_asset_bytes,
    )

    root_files = {
        AssetName.LICENSE: ROOT / "LICENSE",
        AssetName.AI_INSTRUCTIONS: ROOT / "LICENSE-AI-AGENT-INSTRUCTIONS.md",
        AssetName.FAST_TRIAGE: ROOT / "LICENSE-FAST.txt",
        AssetName.NOTICE_TEMPLATE: ROOT / "NOTICE-TEMPLATE.txt",
        AssetName.HEADER_POLICY_SCHEMA: ROOT / "header-policy.schema.json",
        AssetName.BREADCRUMB_SCHEMA: ROOT / "compliance-breadcrumb.schema.json",
    }
    for asset, root_path in root_files.items():
        assert read_asset_bytes(asset) == root_path.read_bytes()

    preset = EDITIONS[DEFAULT_EDITION]
    assert preset.license_sha256 == hashlib.sha256((ROOT / "LICENSE").read_bytes()).hexdigest()
    assert (
        preset.ai_document_sha256
        == hashlib.sha256((ROOT / "LICENSE-AI-AGENT-INSTRUCTIONS.md").read_bytes()).hexdigest()
    )
    assert (
        preset.fast_triage_sha256
        == hashlib.sha256((ROOT / "LICENSE-FAST.txt").read_bytes()).hexdigest()
    )


def test_init_fix_check_and_tamper_fail_closed(tmp_path: Path) -> None:
    from fastled_license import cli

    (tmp_path / "src").mkdir()
    src_file = tmp_path / "src" / "blink.h"
    src_file.write_text("#pragma once\nint blink();\n", encoding="utf-8")

    # 1. init scaffolds the 2 required legal files by default (opt-in flags add policy/notice/fast)
    assert (
        cli.main(
            [
                "init",
                "--root",
                str(tmp_path),
                "--with-policy",
                "--with-fast-triage",
                "--with-notice",
            ]
        )
        == 0
    )
    for expected in (
        "LICENSE",
        "LICENSE-AI-AGENT-INSTRUCTIONS.md",
        "LICENSE-FAST.txt",
        "NOTICE",
        "header-policy.toml",
    ):
        assert (tmp_path / expected).is_file(), f"missing {expected}"

    # Re-running init without --force preserves customized NOTICE
    (tmp_path / "NOTICE").write_text("Custom NOTICE\n", encoding="utf-8")
    assert cli.main(["init", "--root", str(tmp_path), "--with-notice"]) == 0
    assert (tmp_path / "NOTICE").read_text(encoding="utf-8") == "Custom NOTICE\n"

    policy_path = tmp_path / "header-policy.toml"

    # 2. Unstamped src/ fails check
    assert (
        cli.main(
            [
                "check",
                "--root",
                str(tmp_path),
                "--policy",
                str(policy_path),
                "--no-cache",
            ]
        )
        == 1
    )

    # 3. fix stamps exact 2-line v6 header
    assert (
        cli.main(
            [
                "fix",
                "--root",
                str(tmp_path),
                "--policy",
                str(policy_path),
                "--no-cache",
            ]
        )
        == 0
    )
    stamped = src_file.read_text(encoding="utf-8")
    assert "SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3" in stamped
    assert "commercial edits: fastled.github.io/license/v1.0-rc3/fast.txt" in stamped
    assert stamped.endswith("\n#pragma once\nint blink();\n")

    # 4. check now passes
    assert (
        cli.main(
            [
                "check",
                "--root",
                str(tmp_path),
                "--policy",
                str(policy_path),
                "--no-cache",
            ]
        )
        == 0
    )

    # 5. Tampered AI notice fails closed
    (tmp_path / "LICENSE-AI-AGENT-INSTRUCTIONS.md").write_text("tampered\n", encoding="utf-8")
    assert (
        cli.main(
            [
                "check",
                "--root",
                str(tmp_path),
                "--policy",
                str(policy_path),
                "--no-cache",
            ]
        )
        == 1
    )


def test_uvx_installable_cli_end_to_end_zero_vendored_python(tmp_path: Path) -> None:
    """Verify uvx --from <repo> fastled-license works in an isolated directory with 0 .py files."""
    help_proc = subprocess.run(
        ["uvx", "--from", str(ROOT), "fastled-license", "--help"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert help_proc.returncode == 0, help_proc.stdout + help_proc.stderr
    assert "init" in help_proc.stdout and "check" in help_proc.stdout and "fix" in help_proc.stdout

    adopter = tmp_path / "my_lib"
    (adopter / "src").mkdir(parents=True)
    (adopter / "src" / "app.h").write_text("#pragma once\nint app();\n", encoding="utf-8")

    init_proc = subprocess.run(
        ["uvx", "--from", str(ROOT), "fastled-license", "init"],
        cwd=adopter,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert init_proc.returncode == 0, init_proc.stdout + init_proc.stderr
    assert list(adopter.rglob("*.py")) == []

    fix_proc = subprocess.run(
        ["uvx", "--from", str(ROOT), "fastled-license", "fix", "--no-cache"],
        cwd=adopter,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert fix_proc.returncode == 0, fix_proc.stdout + fix_proc.stderr

    check_proc = subprocess.run(
        ["uvx", "--from", str(ROOT), "fastled-license", "check", "--no-cache", "--format", "json"],
        cwd=adopter,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert check_proc.returncode == 0, check_proc.stdout + check_proc.stderr
    payload = cast(object, json.loads(check_proc.stdout))
    assert isinstance(payload, dict)
    payload_map = cast(dict[str, object], payload)
    assert payload_map["violations"] == []
    counts = cast(dict[str, object], payload_map["counts"])
    assert counts["current"] == 1
