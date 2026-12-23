"""RED -> GREEN tests for zero-ceremony minimal header-policy.toml with edition defaults (#115)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import cast

import pytest

from fastled_license import assets, engine
from tools import license_headers as legacy_tool

ROOT = Path(__file__).resolve().parent.parent


def test_minimal_six_line_edition_policy_loads_with_canonical_defaults(tmp_path: Path) -> None:
    policy_path = tmp_path / "header-policy.toml"
    policy_path.write_text(
        'edition = "1.0-rc3"\n'
        'roots = ["src"]\n\n'
        "[[exclusions]]\n"
        'pattern = "src/third_party/**"\n'
        'reason = "Vendored MIT library (preserve upstream notice)"\n',
        encoding="utf-8",
    )

    preset = assets.EDITIONS[assets.EditionName.RC3]
    policy = engine.load_policy(policy_path, "release")
    assert policy.license_id == preset.license_id
    assert policy.header_version == 6
    assert policy.ai_document == preset.ai_document
    assert policy.ai_document_sha256 == preset.ai_document_sha256
    assert policy.triage is not None
    assert policy.triage.document == preset.fast_triage_document
    assert policy.triage.url == preset.fast_triage_url
    assert tuple(policy.roots) == ("src",)
    assert {"h", "hpp", "cpp", "c"}.issubset(policy.extensions)
    assert policy.comments["h"] == "//"
    assert policy.comments["py"] == "#"
    assert len(policy.exclusions) == 1
    assert policy.exclusions[0].pattern == "src/third_party/**"
    assert "Vendored MIT" in policy.exclusions[0].reason

    # Legacy tools/license_headers.py also accepts the compact edition form identically.
    legacy_policy = legacy_tool.load_policy(policy_path, "release")
    assert legacy_policy.license_id == policy.license_id
    assert legacy_policy.ai_document_sha256 == policy.ai_document_sha256
    assert legacy_policy.fast_triage_url == policy.fast_triage_url


def test_minimal_edition_only_policy_defaults_roots_to_src(tmp_path: Path) -> None:
    policy_path = tmp_path / "header-policy.toml"
    policy_path.write_text('edition = "1.0-rc3"\n', encoding="utf-8")

    policy = engine.load_policy(policy_path, "release")
    assert tuple(policy.roots) == ("src",)
    assert policy.exclusions == ()


@pytest.mark.parametrize(
    ("content", "match"),
    [
        ('edition = "9.9-unknown"\n', "unknown.*edition"),
        ('edition = "1.0-rc3"\nroots = ["../escape"]\n', "repository-relative"),
        ('edition = "1.0-rc3"\nroots = ["."]\n', "repository-relative"),
        (
            'edition = "1.0-rc3"\n[[exclusions]]\npattern = "src/x/**"\nreason = "   "\n',
            "reason",
        ),
        ('edition = "1.0-rc3"\nunknown_key = 123\n', "unexpected"),
    ],
)
def test_minimal_policy_rejects_invalid_edition_roots_or_exclusions(
    tmp_path: Path,
    content: str,
    match: str,
) -> None:
    policy_path = tmp_path / "header-policy.toml"
    policy_path.write_text(content, encoding="utf-8")
    with pytest.raises(ValueError, match=match):
        engine.load_policy(policy_path, "release")


def test_init_writes_compact_policy_under_ten_lines() -> None:
    preset = assets.EDITIONS[assets.EditionName.RC3]
    starter = assets.starter_header_policy_toml(preset)
    non_empty = [line for line in starter.splitlines() if line.strip() and not line.startswith("#")]
    assert len(non_empty) <= 5
    assert 'edition = "1.0-rc3"' in starter


def test_header_policy_schema_accepts_both_compact_and_v1_forms() -> None:
    schema = cast(
        dict[str, object],
        json.loads((ROOT / "header-policy.schema.json").read_text(encoding="utf-8")),
    )
    assert "oneOf" in schema
    variants = cast(list[dict[str, object]], schema["oneOf"])
    assert len(variants) == 2
    assert any("edition" in cast(list[str], variant.get("required", [])) for variant in variants)
    assert any(
        "schema_version" in cast(list[str], variant.get("required", [])) for variant in variants
    )
