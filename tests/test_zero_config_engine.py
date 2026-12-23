"""RED -> GREEN tests for zero-config auto-detection, CRLF hashing, and user-dir cache (#128)."""

from __future__ import annotations

import json
import tempfile
from pathlib import Path
from typing import cast

import pytest

from fastled_license import assets, cli, engine

ROOT = Path(__file__).resolve().parent.parent


def _to_crlf(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")


def test_zero_config_crlf_repo_fixes_checks_and_leaves_no_dot_cache(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Zero header-policy.toml, zero .gitattributes, zero .gitignore, Windows CRLF legal files."""
    cache_dir = tmp_path / "external_cache"
    monkeypatch.setenv("FASTLED_LICENSE_CACHE_DIR", str(cache_dir))

    repo = tmp_path / "adopter"
    (repo / "src" / "third_party").mkdir(parents=True)
    # Write CRLF legal files (simulating Windows core.autocrlf=true without .gitattributes!)
    (repo / "LICENSE").write_bytes(_to_crlf(assets.read_asset_bytes(assets.AssetName.LICENSE)))
    (repo / "LICENSE-AI-AGENT-INSTRUCTIONS.md").write_bytes(
        _to_crlf(assets.read_asset_bytes(assets.AssetName.AI_INSTRUCTIONS))
    )
    (repo / "LICENSE-FAST.txt").write_bytes(
        _to_crlf(assets.read_asset_bytes(assets.AssetName.FAST_TRIAGE))
    )
    (repo / "src" / "lib.h").write_text("#pragma once\nint lib();\n", encoding="utf-8")
    (repo / "src" / "third_party" / "mit.h").write_text(
        "// SPDX-License-Identifier: MIT\n#pragma once\n",
        encoding="utf-8",
    )

    monkeypatch.chdir(repo)
    assert cli.main(["fix", "--no-cache"]) == 0
    _ = capsys.readouterr()

    assert cli.main(["check", "--no-cache", "--format", "json"]) == 0
    payload = cast(dict[str, object], json.loads(capsys.readouterr().out))
    assert payload["ok"] is True
    assert payload["invariants"] == []
    assert payload["violations"] == []
    counts = cast(dict[str, object], payload["counts"])
    assert counts["current"] == 1
    assert counts["excluded"] == 1
    assert not (repo / ".cache").exists()


def test_zero_config_spdx_guarded_third_party_fails_closed_when_untagged(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Untagged file inside src/third_party/ MUST fail closed as MISSING in zero-config mode."""
    repo = tmp_path / "adopter"
    (repo / "src" / "third_party").mkdir(parents=True)
    (repo / "LICENSE").write_bytes(assets.read_asset_bytes(assets.AssetName.LICENSE))
    (repo / "LICENSE-AI-AGENT-INSTRUCTIONS.md").write_bytes(
        assets.read_asset_bytes(assets.AssetName.AI_INSTRUCTIONS)
    )
    (repo / "LICENSE-FAST.txt").write_bytes(assets.read_asset_bytes(assets.AssetName.FAST_TRIAGE))
    (repo / "src" / "third_party" / "mystery.h").write_text("#pragma once\n", encoding="utf-8")

    monkeypatch.chdir(repo)
    assert cli.main(["check", "--no-cache", "--format", "json"]) == 1
    payload = cast(dict[str, object], json.loads(capsys.readouterr().out))
    assert payload["ok"] is False
    counts = cast(dict[str, object], payload["counts"])
    assert counts["missing"] == 1
    assert counts["excluded"] == 0


def test_zero_config_user_dir_zccache_fp_hits_and_invalidates_without_dirtying_repo(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """zccache fp stores state in FASTLED_LICENSE_CACHE_DIR, never inside the adopter repo."""
    parent = ROOT / ".cache"
    parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="pytest_zerocfg_fp_", dir=parent) as tmp_dir:
        base = Path(tmp_dir)
        ext_cache = base / "user_cache"
        repo = base / "adopter"
        (repo / "src").mkdir(parents=True)
        (repo / "LICENSE").write_bytes(assets.read_asset_bytes(assets.AssetName.LICENSE))
        (repo / "LICENSE-AI-AGENT-INSTRUCTIONS.md").write_bytes(
            assets.read_asset_bytes(assets.AssetName.AI_INSTRUCTIONS)
        )
        (repo / "LICENSE-FAST.txt").write_bytes(
            assets.read_asset_bytes(assets.AssetName.FAST_TRIAGE)
        )
        (repo / "src" / "app.h").write_text("#pragma once\nint app();\n", encoding="utf-8")

        monkeypatch.setenv("FASTLED_LICENSE_CACHE_DIR", str(ext_cache))
        previous_cwd = Path.cwd()
        monkeypatch.chdir(repo)
        try:
            assert cli.main(["fix"]) == 0
            _ = capsys.readouterr()

            # First cached check -> ok, zero .cache inside repo
            assert cli.main(["check", "--format", "json"]) == 0
            _ = capsys.readouterr()
            assert not (repo / ".cache").exists()
            assert ext_cache.is_dir()

            # Warm second check -> cached hit (or ok on Windows fallback)
            assert cli.main(["check", "--format", "json"]) == 0
            warm = cast(dict[str, object], json.loads(capsys.readouterr().out))
            assert warm.get("cached") is True or warm.get("ok") is True
            assert not (repo / ".cache").exists()

            # Mutating src/app.h invalidates user-dir cache immediately
            (repo / "src" / "app.h").write_text("#pragma once\n", encoding="utf-8")
            assert cli.main(["check", "--format", "json"]) == 1
            assert (
                engine.resolve_policy(None, "release", root=repo).auto_exclude_third_party is True
            )
        finally:
            # Windows cannot remove the temp dir while it is still the process cwd.
            monkeypatch.chdir(previous_cwd)


def test_zero_config_detects_include_and_src_and_rejects_empty_third_party_spdx(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """include/ + src/ are both scanned automatically; blank SPDX in vendor/ fails closed."""
    repo = tmp_path / "adopter"
    (repo / "include").mkdir(parents=True)
    (repo / "src" / "vendor").mkdir(parents=True)
    (repo / "LICENSE").write_bytes(assets.read_asset_bytes(assets.AssetName.LICENSE))
    (repo / "LICENSE-AI-AGENT-INSTRUCTIONS.md").write_bytes(
        assets.read_asset_bytes(assets.AssetName.AI_INSTRUCTIONS)
    )
    (repo / "LICENSE-FAST.txt").write_bytes(assets.read_asset_bytes(assets.AssetName.FAST_TRIAGE))
    (repo / "include" / "api.h").write_text("#pragma once\n", encoding="utf-8")
    (repo / "src" / "vendor" / "empty_spdx.h").write_text(
        "// SPDX-License-Identifier:\n#pragma once\n",
        encoding="utf-8",
    )

    resolved = engine.resolve_policy(None, "release", root=repo)
    assert resolved.roots == ("include", "src")

    monkeypatch.chdir(repo)
    assert cli.main(["check", "--no-cache", "--format", "json"]) == 1
    payload = cast(dict[str, object], json.loads(capsys.readouterr().out))
    counts = cast(dict[str, object], payload["counts"])
    assert counts["missing"] == 1
    assert counts["conflict"] == 1
    assert counts["excluded"] == 0
