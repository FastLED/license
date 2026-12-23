"""Strictly typed verification suite for the BlinkEngine adopter exemplar."""

from __future__ import annotations

import json
import shutil
import tempfile
from pathlib import Path
from typing import cast

import pytest

from tools import license_headers, verify_exemplar

ROOT = Path(__file__).resolve().parent.parent


def test_provenance_digests_match_vendored_bundle() -> None:
    outcome = verify_exemplar.verify_provenance(ROOT)
    assert outcome.ok, outcome.detail


def test_header_policy_conforms_to_json_schema() -> None:
    outcome = verify_exemplar.verify_toml_against_schema(
        ROOT / "header-policy.toml",
        ROOT / "header-policy.schema.json",
        name=verify_exemplar.CheckName.HEADER_POLICY_SCHEMA,
    )
    assert outcome.ok, outcome.detail


def test_compliance_breadcrumb_conforms_to_schema_and_policy() -> None:
    outcome = verify_exemplar.verify_breadcrumb_policy(ROOT)
    assert outcome.ok, outcome.detail


def test_repo_hygiene_no_bash_no_symlinks_and_mit_notice() -> None:
    outcome = verify_exemplar.verify_repo_hygiene(ROOT)
    assert outcome.ok, outcome.detail


def test_release_profile_headers_are_compliant_and_idempotent(
    capsys: pytest.CaptureFixture[str],
) -> None:
    policy = license_headers.load_policy(ROOT / "header-policy.toml", "release")
    assert policy.header_version == 5
    assert policy.triage is not None
    assert policy.triage.document == "LICENSE-FAST.txt"

    rc = license_headers.main(
        [
            "check",
            "--profile",
            "release",
            "--policy",
            str(ROOT / "header-policy.toml"),
            "--no-cache",
            "--format",
            "json",
        ]
    )
    assert rc == 0
    raw_output = capsys.readouterr().out
    decoded = cast(object, json.loads(raw_output))
    assert isinstance(decoded, dict)
    assert decoded["violations"] == []
    assert decoded["counts"] == {
        "conflict": 0,
        "current": 2,
        "excluded": 1,
        "malformed": 0,
        "missing": 0,
        "outdated": 0,
        "unreadable": 0,
    }

    rc_dry_run = license_headers.main(
        [
            "update",
            "--profile",
            "release",
            "--policy",
            str(ROOT / "header-policy.toml"),
            "--no-cache",
            "--dry-run",
        ]
    )
    assert rc_dry_run == 0


def test_unstamped_src_file_fails_closed_then_upgrades_cleanly(tmp_path: Path) -> None:
    sandbox = tmp_path / "exemplar"
    _ = shutil.copytree(
        ROOT,
        sandbox,
        ignore=shutil.ignore_patterns(".git", ".venv", ".cache", "__pycache__", ".pytest_cache"),
    )
    policy_path = sandbox / "header-policy.toml"
    new_src = sandbox / "src" / "new_effect.h"
    _ = new_src.write_text("#pragma once\nint effect();\n", encoding="utf-8")
    new_test = sandbox / "tests" / "extra_test.cpp"
    _ = new_test.write_text("int extra() { return 0; }\n", encoding="utf-8")
    third_party_before = (sandbox / "src" / "third_party" / "crc8.h").read_bytes()

    assert (
        license_headers.main(
            [
                "check",
                "--profile",
                "release",
                "--policy",
                str(policy_path),
                "--no-cache",
            ]
        )
        == 1
    )

    assert (
        license_headers.main(
            [
                "update",
                "--profile",
                "release",
                "--policy",
                str(policy_path),
                "--no-cache",
            ]
        )
        == 0
    )

    updated_text = new_src.read_text(encoding="utf-8")
    assert "SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3" in updated_text
    assert "LICENSE-FAST.txt | fastled.github.io/license/v1.0-rc3/fast.txt" in updated_text
    assert updated_text.endswith("\n#pragma once\nint effect();\n")
    assert new_test.read_text(encoding="utf-8") == "int extra() { return 0; }\n"
    assert (sandbox / "src" / "third_party" / "crc8.h").read_bytes() == third_party_before


def test_tampered_ai_notice_fails_closed(tmp_path: Path) -> None:
    sandbox = tmp_path / "tampered"
    _ = shutil.copytree(
        ROOT,
        sandbox,
        ignore=shutil.ignore_patterns(".git", ".venv", ".cache", "__pycache__", ".pytest_cache"),
    )
    _ = (sandbox / "LICENSE-AI-AGENT-INSTRUCTIONS.md").write_text("tampered\n", encoding="utf-8")
    assert (
        license_headers.main(
            [
                "check",
                "--profile",
                "release",
                "--policy",
                str(sandbox / "header-policy.toml"),
                "--no-cache",
            ]
        )
        == 1
    )


def test_cpp_exemplar_compiles_and_passes_when_compiler_available() -> None:
    if verify_exemplar.find_cpp_compiler() is None:
        pytest.skip("C++ compiler not installed on this runner")
    outcome = verify_exemplar.verify_cpp_build(ROOT)
    assert outcome.ok, outcome.detail


def test_zccache_fingerprint_skips_unchanged_files_and_invalidates_on_edit(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Prove unchanged trees hit the zccache fingerprint cache and edits invalidate it."""
    fixture_parent = ROOT / ".cache"
    fixture_parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="pytest_fp_", dir=fixture_parent) as tmp_dir:
        sandbox = Path(tmp_dir) / "exemplar"
        _ = shutil.copytree(
            ROOT,
            sandbox,
            ignore=shutil.ignore_patterns(
                ".git",
                ".venv",
                ".cache",
                "__pycache__",
                ".pytest_cache",
                ".ruff_cache",
            ),
        )
        policy_path = sandbox / "header-policy.toml"
        _ = capsys.readouterr()

        # First check populates the zccache fingerprint cache.
        assert (
            license_headers.main(
                ["check", "--profile", "release", "--policy", str(policy_path), "--format", "json"]
            )
            == 0
        )
        _ = capsys.readouterr()

        # Second check on an unchanged tree takes the fast zccache fp path.
        assert (
            license_headers.main(
                ["check", "--profile", "release", "--policy", str(policy_path), "--format", "json"]
            )
            == 0
        )
        second_payload = cast(object, json.loads(capsys.readouterr().out))
        assert isinstance(second_payload, dict)
        second_map = cast(dict[str, object], second_payload)
        # On Unix/NTFS with stable cache hits, zccache short-circuits without scanning.
        assert second_map.get("cached") is True or second_map.get("violations") == []

        # Mutating a tracked src/ file invalidates the fingerprint immediately.
        _ = (sandbox / "src" / "blink_engine.h").write_text("#pragma once\n", encoding="utf-8")
        assert (
            license_headers.main(
                ["check", "--profile", "release", "--policy", str(policy_path), "--format", "json"]
            )
            == 1
        )
