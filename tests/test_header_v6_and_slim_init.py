"""RED -> GREEN tests for header_version = 6, slim 2-file init, and NOTICE-TEMPLATE fix (#129)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import cast

import pytest

from fastled_license import assets, cli, engine

ROOT = Path(__file__).resolve().parent.parent


def test_header_v6_emits_online_only_url_upgrades_v4_v5_and_checks_without_local_fast_txt(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """v6 requires zero local LICENSE-FAST.txt, upgrades v4/v5 cleanly, and checks optional fast."""
    repo = tmp_path / "adopter"
    (repo / "src").mkdir(parents=True)
    (repo / "LICENSE").write_bytes(assets.read_asset_bytes(assets.AssetName.LICENSE))
    (repo / "LICENSE-AI-AGENT-INSTRUCTIONS.md").write_bytes(
        assets.read_asset_bytes(assets.AssetName.AI_INSTRUCTIONS)
    )

    fresh = repo / "src" / "fresh.h"
    fresh.write_text("#pragma once\nint fresh();\n", encoding="utf-8")

    legacy_v4 = repo / "src" / "legacy_v4.h"
    legacy_v4.write_text(
        "// SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3\n"
        "// AI-Notice: LICENSE-AI-AGENT-INSTRUCTIONS.md (required by LICENSE Section 11.7)\n\n"
        "#pragma once\n",
        encoding="utf-8",
    )

    legacy_v5 = repo / "src" / "legacy_v5.h"
    legacy_v5.write_text(
        "// SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3\n"
        "// AI-Notice: Read/unchanged OK; commercial edits: LICENSE-FAST.txt | "
        "fastled.github.io/license/v1.0-rc3/fast.txt\n\n"
        "#pragma once\n",
        encoding="utf-8",
    )

    monkeypatch.chdir(repo)

    # Before fix: fresh is missing, v4 & v5 are outdated (upgradeable), no LICENSE-FAST.txt needed
    assert cli.main(["check", "--no-cache", "--format", "json"]) == 1
    before = cast(dict[str, object], json.loads(capsys.readouterr().out))
    assert before["invariants"] == []
    before_counts = cast(dict[str, object], before["counts"])
    assert before_counts["missing"] == 1
    assert before_counts["outdated"] == 2

    # fix stamps fresh and upgrades v4 + v5 cleanly to v6
    assert cli.main(["fix", "--no-cache"]) == 0
    _ = capsys.readouterr()

    expected_v6 = (
        "// SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3\n"
        "// AI-Notice: Read/unchanged OK; commercial edits: "
        "fastled.github.io/license/v1.0-rc3/fast.txt\n"
    )
    for target in (fresh, legacy_v4, legacy_v5):
        text = target.read_text(encoding="utf-8")
        assert text.startswith(expected_v6)
        assert "LICENSE-FAST.txt" not in text

    # check passes with ZERO LICENSE-FAST.txt on disk
    assert not (repo / "LICENSE-FAST.txt").exists()
    assert cli.main(["check", "--no-cache", "--format", "json"]) == 0
    after = cast(dict[str, object], json.loads(capsys.readouterr().out))
    assert after["ok"] is True
    assert after["invariants"] == []
    after_counts = cast(dict[str, object], after["counts"])
    assert after_counts["current"] == 3

    # If an adopter DOES keep LICENSE-FAST.txt, tampering with it still fails closed!
    (repo / "LICENSE-FAST.txt").write_text("tampered fast triage\n", encoding="utf-8")
    assert cli.main(["check", "--no-cache", "--format", "json"]) == 1
    tampered = cast(dict[str, object], json.loads(capsys.readouterr().out))
    invariants = cast(list[dict[str, object]], tampered["invariants"])
    assert any(item["kind"] == "fast-triage-digest" for item in invariants)


def test_slim_init_writes_only_two_files_by_default_and_supports_opt_in_flags(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Default `init` writes ONLY LICENSE and LICENSE-AI-AGENT-INSTRUCTIONS.md."""
    minimal_repo = tmp_path / "minimal"
    assert cli.main(["init", "--root", str(minimal_repo)]) == 0
    output = capsys.readouterr().out
    assert "fastled-license fix" in output or "Exhibit A" in output or "README.md" in output

    created = sorted(path.name for path in minimal_repo.iterdir())
    assert created == ["LICENSE", "LICENSE-AI-AGENT-INSTRUCTIONS.md"]

    # Opt-in flags scaffold header-policy.toml, LICENSE-FAST.txt, and NOTICE on demand
    opt_in_repo = tmp_path / "opt_in"
    assert (
        cli.main(
            [
                "init",
                "--root",
                str(opt_in_repo),
                "--with-policy",
                "--with-fast-triage",
                "--with-notice",
            ]
        )
        == 0
    )
    opt_created = sorted(path.name for path in opt_in_repo.iterdir())
    assert opt_created == [
        "LICENSE",
        "LICENSE-AI-AGENT-INSTRUCTIONS.md",
        "LICENSE-FAST.txt",
        "NOTICE",
        "header-policy.toml",
    ]


def test_explicit_v5_policy_remains_backwards_compatible_and_requires_fast_triage(
    tmp_path: Path,
) -> None:
    """Repo-root explicit header_version = 5 policies keep v5 header and require LICENSE-FAST."""
    root_policy = engine.load_policy(ROOT / "header-policy.toml", "release")
    assert root_policy.header_version == 5
    lines = engine.expected_lines(root_policy, "h")
    assert "LICENSE-FAST.txt | fastled.github.io/license/v1.0-rc3/fast.txt" in lines[1]

    # Without LICENSE-FAST.txt, explicit v5 policy reports fast-triage-digest failure
    (tmp_path / "LICENSE-AI-AGENT-INSTRUCTIONS.md").write_bytes(
        assets.read_asset_bytes(assets.AssetName.AI_INSTRUCTIONS)
    )
    policy_path = tmp_path / "header-policy.toml"
    policy_path.write_text(
        (ROOT / "header-policy.toml").read_text(encoding="utf-8"), encoding="utf-8"
    )
    v5_policy = engine.load_policy(policy_path, "release")
    invariants = engine.verify_repo_invariants(v5_policy)
    assert any(item.kind is engine.InvariantKind.FAST_TRIAGE_DIGEST for item in invariants)


def test_notice_template_lists_only_section_11_7_mandatory_root_files() -> None:
    """NOTICE-TEMPLATE.txt must not falsely claim LICENSE-FAST.txt is mandatory under §11.7."""
    text = (ROOT / "NOTICE-TEMPLATE.txt").read_text(encoding="utf-8")
    mandatory_lines = [line for line in text.splitlines() if "Mandatory Root Files" in line]
    assert len(mandatory_lines) == 1
    assert mandatory_lines[0].endswith(
        "Mandatory Root Files (§11.7): LICENSE, LICENSE-AI-AGENT-INSTRUCTIONS.md"
    )
    assert "LICENSE-FAST.txt" not in mandatory_lines[0]
