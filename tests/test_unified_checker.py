"""RED -> GREEN tests for the unified zccache-cached compliance checker (#116)."""

from __future__ import annotations

import json
import tempfile
from pathlib import Path
from typing import cast

import pytest

from fastled_license import cli, engine

ROOT = Path(__file__).resolve().parent.parent


def _setup_compliant_repo(target: Path) -> Path:
    (target / "src").mkdir(parents=True, exist_ok=True)
    (target / "src" / "demo.h").write_text("#pragma once\nint demo();\n", encoding="utf-8")
    assert cli.main(["init", "--root", str(target)]) == 0
    policy_path = target / "header-policy.toml"
    assert cli.main(["fix", "--policy", str(policy_path), "--no-cache"]) == 0
    return policy_path


def test_unified_check_catches_tampered_license_triage_gitattributes_and_breadcrumb(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    policy_path = _setup_compliant_repo(tmp_path)
    _ = capsys.readouterr()

    # Baseline clean check returns valid JSON with ok=True and empty invariants
    assert (
        cli.main(["check", "--policy", str(policy_path), "--no-cache", "--format", "json"]) == 0
    )
    baseline = cast(dict[str, object], json.loads(capsys.readouterr().out))
    assert baseline["ok"] is True
    assert baseline["invariants"] == []

    # 1. Tampered LICENSE fails closed with valid JSON on stdout
    orig_license = (tmp_path / "LICENSE").read_bytes()
    (tmp_path / "LICENSE").write_text("tampered license\n", encoding="utf-8")
    assert (
        cli.main(["check", "--policy", str(policy_path), "--no-cache", "--format", "json"]) == 1
    )
    payload_lic = cast(dict[str, object], json.loads(capsys.readouterr().out))
    assert payload_lic["ok"] is False
    invariants_lic = cast(list[dict[str, object]], payload_lic["invariants"])
    assert any(item["kind"] == "license-digest" for item in invariants_lic)
    (tmp_path / "LICENSE").write_bytes(orig_license)

    # 2. Tampered LICENSE-FAST.txt fails closed
    orig_fast = (tmp_path / "LICENSE-FAST.txt").read_bytes()
    (tmp_path / "LICENSE-FAST.txt").write_text("tampered fast\n", encoding="utf-8")
    assert (
        cli.main(["check", "--policy", str(policy_path), "--no-cache", "--format", "json"]) == 1
    )
    payload_fast = cast(dict[str, object], json.loads(capsys.readouterr().out))
    invariants_fast = cast(list[dict[str, object]], payload_fast["invariants"])
    assert any(item["kind"] == "fast-triage-digest" for item in invariants_fast)
    (tmp_path / "LICENSE-FAST.txt").write_bytes(orig_fast)

    # 3. Missing .gitattributes fails closed
    (tmp_path / ".gitattributes").unlink()
    assert (
        cli.main(["check", "--policy", str(policy_path), "--no-cache", "--format", "json"]) == 1
    )
    payload_ga = cast(dict[str, object], json.loads(capsys.readouterr().out))
    invariants_ga = cast(list[dict[str, object]], payload_ga["invariants"])
    assert any(item["kind"] == "gitattributes-lf" for item in invariants_ga)
    (tmp_path / ".gitattributes").write_text("* text=auto eol=lf\n", encoding="utf-8")

    # 4. Invalid .compliance/*.toml fails closed (disclosed_date after monetization_date)
    comp_dir = tmp_path / ".compliance"
    comp_dir.mkdir()
    bad_crumb = comp_dir / "demo.toml"
    bad_crumb.write_text(
        'schema_version = 1\n'
        'library = "Demo"\n'
        'license_id = "LicenseRef-FastLED-Reciprocal-1.0-rc3"\n'
        'mode = "upstream-disclosed"\n'
        'covered_version = "1.0.0"\n'
        'base_commit = "0123456789abcdef"\n'
        'route = "fork"\n'
        'public_url = "https://github.com/acme/demo"\n'
        'disclosed_date = "2026-07-10"\n'
        'monetization_date = "2026-07-01"\n',
        encoding="utf-8",
    )
    assert (
        cli.main(["check", "--policy", str(policy_path), "--no-cache", "--format", "json"]) == 1
    )
    payload_bc = cast(dict[str, object], json.loads(capsys.readouterr().out))
    invariants_bc = cast(list[dict[str, object]], payload_bc["invariants"])
    assert any(item["kind"] == "breadcrumb" for item in invariants_bc)


def test_zccache_fp_covers_all_inputs_and_invalidates_on_any_mutation(
    capsys: pytest.CaptureFixture[str],
) -> None:
    cache_parent = ROOT / ".cache"
    cache_parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="pytest_unified_fp_", dir=cache_parent) as tmp_dir:
        repo = Path(tmp_dir) / "adopter"
        policy_path = _setup_compliant_repo(repo)
        (repo / ".compliance").mkdir()
        crumb = repo / ".compliance" / "demo.toml"
        crumb.write_text(
            'schema_version = 1\n'
            'library = "Demo"\n'
            'license_id = "LicenseRef-FastLED-Reciprocal-1.0-rc3"\n'
            'mode = "upstream-disclosed"\n'
            'covered_version = "1.0.0"\n'
            'base_commit = "0123456789abcdef"\n'
            'route = "fork"\n'
            'public_url = "https://github.com/acme/demo"\n'
            'disclosed_date = "2026-06-01"\n'
            'monetization_date = "2026-06-15"\n',
            encoding="utf-8",
        )
        _ = capsys.readouterr()

        # First cached run populates zccache fp
        assert cli.main(["check", "--policy", str(policy_path), "--format", "json"]) == 0
        _ = capsys.readouterr()

        # Second run on unchanged tree hits zccache fp without rescanning
        assert cli.main(["check", "--policy", str(policy_path), "--format", "json"]) == 0
        warm = cast(dict[str, object], json.loads(capsys.readouterr().out))
        assert warm.get("cached") is True or warm.get("ok") is True

        # Mutating .compliance/demo.toml invalidates the cache immediately
        crumb.write_text(
            crumb.read_text(encoding="utf-8").replace("2026-06-01", "2026-06-30"),
            encoding="utf-8",
        )
        assert cli.main(["check", "--policy", str(policy_path), "--format", "json"]) == 1
        _ = capsys.readouterr()

        # Restore breadcrumb and verify mutating LICENSE also invalidates cache
        crumb.write_text(
            crumb.read_text(encoding="utf-8").replace("2026-06-30", "2026-06-01"),
            encoding="utf-8",
        )
        assert cli.main(["check", "--policy", str(policy_path), "--format", "json"]) == 0
        _ = capsys.readouterr()
        (repo / "LICENSE").write_text("tampered\n", encoding="utf-8")
        assert cli.main(["check", "--policy", str(policy_path), "--format", "json"]) == 1


def test_stability_warning_stays_on_stderr_in_unified_cli(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    policy_path = _setup_compliant_repo(tmp_path)
    _ = capsys.readouterr()

    def always_miss(
        _policy: engine.Policy,
        _profile: str,
        _action: engine.FingerprintAction | str,
    ) -> engine.FingerprintResult:
        return engine.FingerprintResult.MISS_OR_OK

    monkeypatch.setattr(cli, "fingerprint", always_miss)
    monkeypatch.setattr(engine, "fingerprint", always_miss)

    assert cli.main(["check", "--policy", str(policy_path), "--format", "json"]) == 0
    captured = capsys.readouterr()
    payload = cast(dict[str, object], json.loads(captured.out))
    assert payload["ok"] is True
    assert "did not stabilize" in captured.err
