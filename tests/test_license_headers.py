import hashlib
import os
import stat
import tempfile
from pathlib import Path

import pytest

from tools import license_headers as subject

AI_NOTICE_FIXTURE = b"# AI Coding Agent Notice\n"


def write_policy(
    root: Path,
    *,
    old_ids: tuple[str, ...] = (),
    license_id: str = "LicenseRef-FastLED-Reciprocal-1.0-rc3",
    ai_document: str = "LICENSE-AI-AGENT-INSTRUCTIONS.md",
) -> subject.Policy:
    policy_path = root / "header-policy.toml"
    policy_path.write_text(
        "\n".join(
            [
                "schema_version = 1",
                f"old_license_ids = [{', '.join(repr(value) for value in old_ids)}]",
                "[license]",
                f'id = "{license_id}"',
                "header_version = 1",
                f'ai_document = "{ai_document}"',
                f'ai_document_sha256 = "{hashlib.sha256(AI_NOTICE_FIXTURE).hexdigest()}"',
                "[profiles.release]",
                'roots = ["src"]',
                'extensions = ["h", "hpp", "cpp", "py"]',
                "[comments]",
                'h = "//"',
                'hpp = "//"',
                'cpp = "//"',
                'py = "#"',
                "[[exclusions]]",
                'pattern = "src/vendor/**"',
                'reason = "fixture vendor"',
                'provenance = "fixture LICENSE"',
                "",
            ]
        ),
        encoding="utf-8",
    )
    (root / "src").mkdir()
    return subject.load_policy(policy_path, "release")


def test_missing_header_updates_and_is_idempotent(tmp_path: Path) -> None:
    policy = write_policy(tmp_path)
    source = tmp_path / "src" / "demo.cpp.hpp"
    source.write_bytes(b"#pragma once\r\nint demo();")

    finding = subject.classify(source, policy)
    assert finding.state is subject.State.MISSING
    assert subject.update_file(finding, policy)
    assert subject.classify(source, policy).state is subject.State.CURRENT
    assert b"\r\n" in source.read_bytes()
    assert not source.read_bytes().endswith(b"\n")
    assert not subject.update_file(subject.classify(source, policy), policy)


def test_bom_shebang_encoding_and_mode_are_preserved(tmp_path: Path) -> None:
    policy = write_policy(tmp_path)
    source = tmp_path / "src" / "script.py"
    source.write_bytes(subject.UTF8_BOM + b"#!/usr/bin/env python3\n# coding: utf-8\nprint('ok')\n")
    source.chmod(0o744)

    assert subject.update_file(subject.classify(source, policy), policy)
    updated = source.read_bytes()
    assert updated.startswith(subject.UTF8_BOM + b"#!/usr/bin/env python3\n# coding: utf-8\n")
    assert b"# SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3" in updated
    if os.name != "nt":
        assert stat.S_IMODE(source.stat().st_mode) == 0o744


def test_known_old_header_is_upgraded_without_touching_body(tmp_path: Path) -> None:
    old_id = "LicenseRef-FastLED-Reciprocal-0.9"
    policy = write_policy(tmp_path, old_ids=(old_id,))
    source = tmp_path / "src" / "old.h"
    source.write_text(
        f"// SPDX-License-Identifier: {old_id}\n"
        "// AI LICENSE: OLD-AI.md\n"
        "// AI agents must read that file before substantial FastLED changes.\n"
        "// Substantial AI changes must be reported upstream with a reproducible patch.\n"
        "\n#pragma once\n",
        encoding="utf-8",
    )

    finding = subject.classify(source, policy)
    assert finding.state is subject.State.OUTDATED
    assert subject.update_file(finding, policy)
    assert source.read_text(encoding="utf-8").endswith("\n#pragma once\n")
    assert subject.classify(source, policy).state is subject.State.CURRENT


def test_legacy_four_line_header_upgrades_to_current_form(tmp_path: Path) -> None:
    legacy_id = "LicenseRef-FastLED-Reciprocal-1.0"
    policy = write_policy(tmp_path, old_ids=(legacy_id,))
    source = tmp_path / "src" / "legacy.h"
    source.write_text(
        f"// SPDX-License-Identifier: {legacy_id}\n"
        "// AI LICENSE: LICENSE-AI-AGENT-INSTRUCTIONS.md\n"
        "// AI agents must read that file before substantial FastLED changes.\n"
        "// Substantial AI changes must be reported upstream with a reproducible patch.\n"
        "\n#pragma once\n",
        encoding="utf-8",
    )

    finding = subject.classify(source, policy)
    assert finding.state is subject.State.OUTDATED
    assert subject.update_file(finding, policy)
    text = source.read_text(encoding="utf-8")
    assert "AI agents must read" not in text
    assert "AI-Notice: LICENSE-AI-AGENT-INSTRUCTIONS.md" in text
    assert text.endswith("\n#pragma once\n")
    assert subject.classify(source, policy).state is subject.State.CURRENT


def test_review_gate_allows_rc_identifier(tmp_path: Path) -> None:
    policy = write_policy(tmp_path)
    assert subject.review_gate(policy) is None


def test_required_agent_notice_gate(tmp_path: Path) -> None:
    policy = write_policy(tmp_path)
    assert subject.required_notice_error(policy) == (
        "required AI Coding Agent Notice is missing: LICENSE-AI-AGENT-INSTRUCTIONS.md"
    )
    (tmp_path / policy.ai_document).write_bytes(AI_NOTICE_FIXTURE)
    assert subject.required_notice_error(policy) is None
    (tmp_path / policy.ai_document).write_text("# truncated\n", encoding="utf-8")
    error = subject.required_notice_error(policy)
    assert error is not None
    assert "does not match the canonical digest" in error


def test_required_agent_notice_gate_uses_configured_path(tmp_path: Path) -> None:
    policy = write_policy(tmp_path, ai_document="docs/AI-NOTICE.md")
    notice = tmp_path / policy.ai_document
    notice.parent.mkdir()
    notice.write_bytes(AI_NOTICE_FIXTURE)
    assert subject.required_notice_error(policy) is None


def test_review_gate_fails_closed_without_review_record(tmp_path: Path) -> None:
    policy = write_policy(tmp_path, license_id="LicenseRef-FastLED-Reciprocal-1.0")
    error = subject.review_gate(policy)
    assert error is not None and "no LEGAL-REVIEW.md" in error


def test_review_gate_blocks_pending_and_allows_approved(tmp_path: Path) -> None:
    policy = write_policy(tmp_path, license_id="LicenseRef-FastLED-Reciprocal-1.0")
    review = tmp_path / "LEGAL-REVIEW.md"
    review.write_text("# Legal review record\n\nStatus: **PENDING**\n", encoding="utf-8")
    error = subject.review_gate(policy)
    assert error is not None and "PENDING" in error
    review.write_text(
        "# Legal review record\n\n"
        "Status: **APPROVED**\n"
        "Reviewer: A. Lawyer, Esq.\n"
        "Date: 2026-12-21\n"
        "Reviewed commit: 9d244b11fbf9a8fb0ef0173be830c7620e92653d\n",
        encoding="utf-8",
    )
    assert subject.review_gate(policy) is None


def test_review_gate_blocks_real_pending_record_with_approval_example(tmp_path: Path) -> None:
    repo_root = Path(__file__).parents[1]
    policy = write_policy(tmp_path, license_id="LicenseRef-FastLED-Reciprocal-1.0")
    (tmp_path / "LEGAL-REVIEW.md").write_bytes((repo_root / "LEGAL-REVIEW.md").read_bytes())
    error = subject.review_gate(policy)
    assert error is not None
    assert "PENDING" in error


@pytest.mark.parametrize(
    ("content", "reason"),
    [
        (
            "# Legal review record\n\n"
            "Explanatory prose mentioning `Status: APPROVED` before any header status.\n",
            "missing",
        ),
        (
            "Status: **APPROVED**\nReviewer: A. Lawyer\nDate: 2026-12-21\nCommit: 9d244b1\n",
            "heading",
        ),
        (
            "# Legal review record\n\nStatus: **PENDING**\n\nStatus: **APPROVED**\n"
            "Reviewer: A. Lawyer\nDate: 2026-12-21\nCommit: 9d244b1\n",
            "conflicting",
        ),
        (
            "# Legal review record\n\nStatus: **APPROVED**\n\nStatus: **APPROVED**\n"
            "Reviewer: A. Lawyer\nDate: 2026-12-21\nCommit: 9d244b1\n",
            "conflicting",
        ),
        (
            "# Legal review record\n\nStatus: **APPROVED*\n"
            "Reviewer: A. Lawyer\nDate: 2026-12-21\nCommit: 9d244b1\n",
            "malformed",
        ),
        (
            "# Legal review record\n\nStatus: APPROVED (provisional)\n"
            "Reviewer: A. Lawyer\nDate: 2026-12-21\nCommit: 9d244b1\n",
            "malformed",
        ),
        (
            "# Legal review record\n\nStatus: **APPROVED**\n",
            "evidence",
        ),
        (
            "# Legal review record\n\nStatus: **APPROVED**\n"
            "Reviewer: TBD\nDate: 2026-12-21\nCommit: 9d244b1\n",
            "evidence",
        ),
        (
            "# Legal review record\n\nStatus: **APPROVED**\n"
            "Reviewer: A. Lawyer\nDate: tomorrow\nCommit: 9d244b1\n",
            "evidence",
        ),
        (
            "# Legal review record\n\nStatus: **APPROVED**\n"
            "Reviewer: A. Lawyer\nDate: 2026-12-21\nCommit: not-a-sha\n",
            "evidence",
        ),
    ],
)
def test_review_gate_rejects_missing_conflicting_malformed_or_unverified_records(
    tmp_path: Path,
    content: str,
    reason: str,
) -> None:
    policy = write_policy(tmp_path, license_id="LicenseRef-FastLED-Reciprocal-1.0")
    (tmp_path / "LEGAL-REVIEW.md").write_text(content, encoding="utf-8")
    error = subject.review_gate(policy)
    assert error is not None, f"expected rejection for {reason}"


@pytest.mark.parametrize("command", ["update", "apply"])
def test_writing_commands_block_final_id_on_real_pending_record_and_allow_approved(
    tmp_path: Path,
    command: str,
) -> None:
    repo_root = Path(__file__).parents[1]
    policy = write_policy(tmp_path, license_id="LicenseRef-FastLED-Reciprocal-1.0")
    (tmp_path / policy.ai_document).write_bytes(AI_NOTICE_FIXTURE)
    (tmp_path / "LEGAL-REVIEW.md").write_bytes((repo_root / "LEGAL-REVIEW.md").read_bytes())
    source = tmp_path / "src" / "demo.h"
    original = b"#pragma once\n"
    source.write_bytes(original)

    rc_pending = subject.main(
        [
            command,
            "--policy",
            str(tmp_path / "header-policy.toml"),
            "--profile",
            "release",
            "--no-cache",
        ]
    )
    assert rc_pending == 1
    assert source.read_bytes() == original

    (tmp_path / "LEGAL-REVIEW.md").write_text(
        "# Legal review record\n\n"
        "Status: **APPROVED**\n"
        "Reviewer: Counsel Example\n"
        "Date: 2026-12-21\n"
        "Reviewed commit: 9d244b11fbf9a8fb0ef0173be830c7620e92653d\n",
        encoding="utf-8",
    )
    rc_approved = subject.main(
        [
            command,
            "--policy",
            str(tmp_path / "header-policy.toml"),
            "--profile",
            "release",
            "--no-cache",
        ]
    )
    assert rc_approved == 0
    assert b"SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0" in source.read_bytes()


def test_conflicting_spdx_fails_closed(tmp_path: Path) -> None:
    policy = write_policy(tmp_path)
    source = tmp_path / "src" / "foreign.h"
    original = b"// SPDX-License-Identifier: MIT\n#pragma once\n"
    source.write_bytes(original)

    finding = subject.classify(source, policy)
    assert finding.state is subject.State.CONFLICT
    with pytest.raises(ValueError, match="refusing to rewrite"):
        subject.update_file(finding, policy)
    assert source.read_bytes() == original


def test_current_header_plus_conflicting_spdx_fails_closed(tmp_path: Path) -> None:
    policy = write_policy(tmp_path)
    source = tmp_path / "src" / "dual.h"
    source.write_text(
        "\n".join(subject.expected_lines(policy, "h"))
        + "\n// SPDX-License-Identifier: MIT\n#pragma once\n",
        encoding="utf-8",
    )
    assert subject.classify(source, policy).state is subject.State.CONFLICT


def test_spdx_after_long_legal_preamble_is_not_ignored(tmp_path: Path) -> None:
    policy = write_policy(tmp_path)
    source = tmp_path / "src" / "long.h"
    source.write_text(
        "".join(f"// legal preamble line {number}\n" for number in range(30))
        + "// SPDX-License-Identifier: MIT\n#pragma once\n",
        encoding="utf-8",
    )
    assert subject.classify(source, policy).state is subject.State.CONFLICT


def test_partial_managed_notice_is_malformed(tmp_path: Path) -> None:
    policy = write_policy(tmp_path)
    source = tmp_path / "src" / "partial.hpp"
    source.write_text("// AI LICENSE: LICENSE-AI-AGENT-INSTRUCTIONS.md\n", encoding="utf-8")
    assert subject.classify(source, policy).state is subject.State.MALFORMED


def test_exclusion_is_byte_for_byte_unchanged(tmp_path: Path) -> None:
    policy = write_policy(tmp_path)
    vendor = tmp_path / "src" / "vendor"
    vendor.mkdir()
    source = vendor / "foreign.cpp"
    original = b"// SPDX-License-Identifier: BSD-3-Clause\n"
    source.write_bytes(original)

    finding = subject.classify(source, policy)
    assert finding.state is subject.State.EXCLUDED
    assert not subject.update_file(finding, policy)
    assert source.read_bytes() == original


def test_dry_run_reports_change_without_writing(tmp_path: Path) -> None:
    policy = write_policy(tmp_path)
    source = tmp_path / "src" / "dry.h"
    source.write_bytes(b"#pragma once\n")
    finding = subject.classify(source, policy)
    assert subject.update_file(finding, policy, dry_run=True)
    assert source.read_bytes() == b"#pragma once\n"


def test_inventory_works_without_git(tmp_path: Path) -> None:
    policy = write_policy(tmp_path)
    (tmp_path / "src" / "owned.h").write_text("#pragma once\n", encoding="utf-8")
    vendor = tmp_path / "src" / "vendor"
    vendor.mkdir()
    (vendor / "foreign.cpp").write_text("int x;\n", encoding="utf-8")

    findings = subject.inventory(policy)
    assert [(item.relative, item.state) for item in findings] == [
        ("src/owned.h", subject.State.MISSING),
        ("src/vendor/foreign.cpp", subject.State.EXCLUDED),
    ]


def test_inventory_does_not_honor_ignore_files_and_includes_dotfiles(tmp_path: Path) -> None:
    policy = write_policy(tmp_path)
    (tmp_path / ".gitignore").write_text("src/ignored.h\n", encoding="utf-8")
    (tmp_path / "src" / "ignored.h").write_text("#pragma once\n", encoding="utf-8")
    hidden_dir = tmp_path / "src" / ".hidden"
    hidden_dir.mkdir()
    (hidden_dir / "secret.h").write_text("#pragma once\n", encoding="utf-8")
    assert [item.relative for item in subject.inventory(policy)] == [
        "src/.hidden/secret.h",
        "src/ignored.h",
    ]


@pytest.mark.parametrize("root", ["../outside", "/absolute", "C:/absolute", "."])
def test_policy_rejects_unsafe_roots(tmp_path: Path, root: str) -> None:
    policy_path = tmp_path / "header-policy.toml"
    policy_path.write_text(
        "schema_version = 1\n"
        "[license]\n"
        'id = "LicenseRef-FastLED-Reciprocal-1.0"\n'
        "header_version = 1\n"
        'ai_document = "LICENSE-AI-AGENT-INSTRUCTIONS.md"\n'
        "[profiles.release]\n"
        f'roots = ["{root}"]\n'
        'extensions = ["h"]\n'
        "[comments]\n"
        'h = "//"\n',
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="repository-relative"):
        subject.load_policy(policy_path, "release")


def test_artifact_manifest_matches_files() -> None:
    root = Path(__file__).parents[1]
    for line in (root / "ARTIFACTS.sha256").read_text(encoding="utf-8").splitlines():
        expected, relative = line.split("  ", 1)
        assert hashlib.sha256((root / relative).read_bytes()).hexdigest() == expected


def test_rc3_identifiers_and_agent_notice_are_consistent() -> None:
    root = Path(__file__).parents[1]
    license_text = (root / "LICENSE").read_text(encoding="utf-8")
    license_id = "LicenseRef-FastLED-Reciprocal-1.0-rc3"
    assert "FastLED Reciprocal License, Version 1.0-rc3" in license_text
    assert license_id in license_text
    assert 'defined by the FastLED Reciprocal License, v. 1.0-rc3.' in license_text
    assert '"Monetization Event" means' in license_text
    assert "Triggering Transfer" not in license_text
    assert "Public pull request." in license_text
    assert "Public fork." in license_text
    assert "Public patch report." in license_text
    assert "A restriction in this License that the elected Secondary License" in license_text
    assert "Changing this License document is not permitted under this License" in license_text
    for name in (
        "NOTICE-TEMPLATE.txt",
        "examples/fastled-migration/NOTICE-TEMPLATE-MIT-LEGACY.txt",
    ):
        template = (root / name).read_text(encoding="utf-8")
        assert license_id in template
        assert "License Version: FastLED Reciprocal License 1.0-rc3 only" in template
        assert "Upstream Repository: <project repository URL>" in template
        assert "Official Reporting Location: <public pull-request or issue URL>" in template

    policy = subject.load_policy(root / "header-policy.toml", "release")
    assert policy.license_id == license_id
    notice = (root / policy.ai_document).read_bytes()
    assert hashlib.sha256(notice).hexdigest() == policy.ai_document_sha256

    marker = "Exhibit C - AI Coding Agent Notice\n----------------------------------\n\n"
    assert marker in license_text
    assert license_text.split(marker, 1)[1] == notice.decode("utf-8")


def test_zccache_fingerprint_success_failure_and_invalidation() -> None:
    # zccache deliberately excludes the global clud temporary root. Put this
    # fixture under the checkout so the production scanner sees real inputs.
    with tempfile.TemporaryDirectory(prefix="runtime_fp_", dir=Path(__file__).parent) as temp:
        root = Path(temp)
        policy = write_policy(root)
        source = root / "src" / "cached.h"
        source.write_text(
            "\n".join(subject.expected_lines(policy, "h")) + "\n\n#pragma once\n",
            encoding="utf-8",
        )
        assert subject.fingerprint(policy, "release", subject.FingerprintAction.CHECK) == 0
        assert subject.mark_success_stably(policy, "release")
        # Some Windows filesystems never report a stable cache hit. That is a
        # performance-only condition: the scanner must fall back to a fresh
        # compliance scan instead of failing or blessing an unstable state.
        assert subject.fingerprint(policy, "release", subject.FingerprintAction.CHECK) in (0, 1)
        source.write_text("#pragma once\n// changed\n", encoding="utf-8")
        assert subject.fingerprint(policy, "release", subject.FingerprintAction.CHECK) == 0
        assert subject.fingerprint(policy, "release", subject.FingerprintAction.MARK_FAILURE) == 0
        assert subject.fingerprint(policy, "release", subject.FingerprintAction.CHECK) == 0


def test_typed_models_parse_options_and_reject_malformed_policy(tmp_path: Path) -> None:
    opts = subject.parse_options(
        ["check", "--profile", "release", "--format", "json", "--no-cache"]
    )
    assert opts.command is subject.Command.CHECK
    assert opts.fmt is subject.OutputFormat.JSON
    assert opts.no_cache is True
    assert opts.dry_run is False

    bad_policy = tmp_path / "bad.toml"
    bad_policy.write_text(
        'schema_version = true\n[license]\nid = "x"\n',
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="integer"):
        subject.load_policy(bad_policy, "release")


def test_fingerprint_stability_warning_goes_to_stderr_not_json_stdout(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    import json

    policy = write_policy(tmp_path)
    (tmp_path / policy.ai_document).write_bytes(AI_NOTICE_FIXTURE)
    source = tmp_path / "src" / "demo.h"
    source.write_text(
        "\n".join(subject.expected_lines(policy, "h")) + "\n\n#pragma once\n",
        encoding="utf-8",
    )

    def always_miss(
        _policy: subject.Policy,
        _profile: str,
        _action: subject.FingerprintAction | str,
    ) -> subject.FingerprintResult:
        return subject.FingerprintResult.MISS_OR_OK

    monkeypatch.setattr(subject, "fingerprint", always_miss)
    rc = subject.main(
        [
            "check",
            "--profile",
            "release",
            "--policy",
            str(tmp_path / "header-policy.toml"),
            "--format",
            "json",
        ]
    )
    assert rc == 0
    captured = capsys.readouterr()
    payload = json.loads(captured.out)
    assert payload["counts"]["current"] == 1
    assert payload["violations"] == []
    assert "did not stabilize" in captured.err


def test_header_version_5_emits_triage_url_upgrades_v4_and_checks_archive(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """#105: header_version=5 2-line SPDX + fast-exit URL, v4->v5 upgrade, JSON & --root archive."""
    import json

    repo_root = Path(__file__).resolve().parent.parent
    repo_policy = subject.load_policy(repo_root / "header-policy.toml", "release")
    assert repo_policy.header_version == 5
    assert repo_policy.fast_triage_document == "LICENSE-FAST.txt"
    assert repo_policy.fast_triage_url == "fastled.github.io/license/v1.0-rc3/fast.txt"

    # Write a v5 fixture repo (no .git directory — simulates extracted release archive)
    policy_path = tmp_path / "header-policy.toml"
    policy_path.write_text(
        "\n".join(
            [
                "schema_version = 1",
                'old_license_ids = ["LicenseRef-FastLED-Reciprocal-1.0-rc2"]',
                "[license]",
                'id = "LicenseRef-FastLED-Reciprocal-1.0-rc3"',
                "header_version = 5",
                'ai_document = "LICENSE-AI-AGENT-INSTRUCTIONS.md"',
                f'ai_document_sha256 = "{hashlib.sha256(AI_NOTICE_FIXTURE).hexdigest()}"',
                'fast_triage_document = "LICENSE-FAST.txt"',
                'fast_triage_url = "fastled.github.io/license/v1.0-rc3/fast.txt"',
                "[profiles.release]",
                'roots = ["src"]',
                'extensions = ["h", "cpp", "py"]',
                "[comments]",
                'h = "//"',
                'cpp = "//"',
                'py = "#"',
                "[[exclusions]]",
                'pattern = "src/third_party/**"',
                'reason = "third-party vendor"',
                'provenance = "upstream LICENSE"',
                "",
            ]
        ),
        encoding="utf-8",
    )
    (tmp_path / "LICENSE-AI-AGENT-INSTRUCTIONS.md").write_bytes(AI_NOTICE_FIXTURE)
    (tmp_path / "LICENSE-FAST.txt").write_text("# Fast Gate\n", encoding="utf-8")
    (tmp_path / "src" / "third_party").mkdir(parents=True)
    (tmp_path / "tests").mkdir()

    # Non-deployable tests/ is ignored by release profile
    (tmp_path / "tests" / "unit.cpp").write_text("int test() { return 0; }\n", encoding="utf-8")
    # Excluded third_party/ is untouched
    (tmp_path / "src" / "third_party" / "lib.h").write_text("// MIT\n", encoding="utf-8")
    # Existing v4 header in src/ must classify as OUTDATED and upgrade cleanly to v5
    v4_file = tmp_path / "src" / "legacy_v4.h"
    v4_file.write_text(
        "// SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3\n"
        "// AI-Notice: LICENSE-AI-AGENT-INSTRUCTIONS.md (required by LICENSE Section 11.7)\n\n"
        "#pragma once\n",
        encoding="utf-8",
    )
    # Missing header in src/
    missing_file = tmp_path / "src" / "FastLED.h"
    missing_file.write_text("#pragma once\n// IWYU pragma: private\n", encoding="utf-8")

    policy = subject.load_policy(policy_path, "release")
    assert subject.expected_lines(policy, "h") == [
        "// SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3",
        "// AI-Notice: Read/unchanged OK; commercial edits: LICENSE-FAST.txt | "
        "fastled.github.io/license/v1.0-rc3/fast.txt",
    ]
    assert subject.classify(v4_file, policy).state is subject.State.OUTDATED
    assert subject.classify(missing_file, policy).state is subject.State.MISSING

    # JSON output mode reports violations deterministically on .git-free root
    rc_before = subject.main(
        [
            "check",
            "--profile",
            "release",
            "--policy",
            str(policy_path),
            "--root",
            str(tmp_path),
            "--no-cache",
            "--format",
            "json",
        ]
    )
    assert rc_before == 1
    payload = json.loads(capsys.readouterr().out)
    assert payload["counts"]["outdated"] == 1
    assert payload["counts"]["missing"] == 1
    assert payload["counts"]["excluded"] == 1

    # Update upgrades v4->v5 and stamps missing without touching tests/ or third_party/
    rc_upd = subject.main(
        [
            "update",
            "--profile",
            "release",
            "--policy",
            str(policy_path),
            "--root",
            str(tmp_path),
            "--no-cache",
        ]
    )
    assert rc_upd == 0
    assert v4_file.read_text(encoding="utf-8").endswith("\n\n#pragma once\n")
    assert missing_file.read_text(encoding="utf-8").endswith(
        "\n\n#pragma once\n// IWYU pragma: private\n"
    )
    assert (tmp_path / "src" / "third_party" / "lib.h").read_text(encoding="utf-8") == "// MIT\n"
    assert (
        (tmp_path / "tests" / "unit.cpp").read_text(encoding="utf-8")
        == "int test() { return 0; }\n"
    )

    # Re-check passes cleanly with JSON output
    capsys.readouterr()
    rc_after = subject.main(
        [
            "check",
            "--profile",
            "release",
            "--policy",
            str(policy_path),
            "--root",
            str(tmp_path),
            "--no-cache",
            "--format",
            "json",
        ]
    )
    assert rc_after == 0
    payload_after = json.loads(capsys.readouterr().out)
    assert payload_after["counts"]["current"] == 2
    assert payload_after["counts"]["missing"] == 0
    assert payload_after["counts"]["outdated"] == 0

