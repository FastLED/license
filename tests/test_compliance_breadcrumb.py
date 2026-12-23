"""RED -> GREEN tests for .compliance/<project>.toml schema and Lean check-compliance CLI (#106)."""

from __future__ import annotations

import json
import subprocess
from datetime import date
from pathlib import Path

import pytest

from formal.scenario import find_lean

ROOT = Path(__file__).resolve().parent.parent


def _has_lean() -> bool:
    try:
        find_lean()
        return True
    except RuntimeError:
        return False


def test_breadcrumb_schema_and_template_exist() -> None:
    schema_path = ROOT / "compliance-breadcrumb.schema.json"
    tpl_path = ROOT / "examples/compliance-breadcrumb-template.toml"
    assert schema_path.is_file()
    assert tpl_path.is_file()
    schema = json.loads(schema_path.read_text(encoding="utf8"))
    assert schema["properties"]["mode"]["enum"] == [
        "unmodified",
        "upstream-disclosed",
        "commercial-permission",
    ]


def test_check_compliance_validates_all_three_modes_and_rejects_bad_records(
    tmp_path: Path,
) -> None:
    from tools.check_compliance import evaluate_breadcrumb, load_breadcrumb

    # 1. Valid unmodified
    f_unmod = tmp_path / ".compliance/fastled.toml"
    f_unmod.parent.mkdir(parents=True)
    f_unmod.write_text(
        'schema_version = 1\n'
        'library = "FastLED"\n'
        'license_id = "LicenseRef-FastLED-Reciprocal-1.0-rc3"\n'
        'mode = "unmodified"\n'
        'covered_version = "4.0.0"\n'
        'base_commit = "a1b2c3d4e5f60718293a4b5c6d7e8f9012345678"\n'
        'tree_sha256 = "' + ("a" * 64) + '"\n',
        encoding="utf8",
    )
    res_unmod = evaluate_breadcrumb(load_breadcrumb(f_unmod), as_of=date(2026, 12, 23))
    assert res_unmod.ok and res_unmod.verdict == "clear"

    # 2. Valid upstream-disclosed (§11.3(c))
    f_up = tmp_path / ".fastled-compliance.toml"
    f_up.write_text(
        'schema_version = 1\n'
        'library = "FastLED"\n'
        'license_id = "LicenseRef-FastLED-Reciprocal-1.0-rc3"\n'
        'mode = "upstream-disclosed"\n'
        'covered_version = "4.0.1-acme.1"\n'
        'base_commit = "a1b2c3d4e5f60718293a4b5c6d7e8f9012345678"\n'
        'route = "fork"\n'
        'public_url = "https://github.com/acme/FastLED/tree/acme-4.0.1"\n'
        'disclosed_date = "2026-06-01"\n'
        'monetization_date = "2026-06-15"\n',
        encoding="utf8",
    )
    res_up = evaluate_breadcrumb(load_breadcrumb(f_up), as_of=date(2026, 12, 23))
    assert res_up.ok and res_up.verdict == "clear"

    # Late disclosure (disclosed AFTER monetization) -> violation
    f_late = tmp_path / "late.toml"
    f_late.write_text(
        f_up.read_text(encoding="utf8").replace(
            'disclosed_date = "2026-06-01"', 'disclosed_date = "2026-06-20"'
        ),
        encoding="utf8",
    )
    res_late = evaluate_breadcrumb(load_breadcrumb(f_late), as_of=date(2026, 12, 23))
    assert not res_late.ok and res_late.verdict == "violation"

    # 3. Valid commercial-permission (§11.3(g))
    f_comm = tmp_path / "commercial.toml"
    f_comm.write_text(
        'schema_version = 1\n'
        'library = "FastLED"\n'
        'license_id = "LicenseRef-FastLED-Reciprocal-1.0-rc3"\n'
        'mode = "commercial-permission"\n'
        'covered_version = "4.0.x"\n'
        'scope = ["products/halo-v2/**"]\n'
        'grantor = "FastLED Copyright Holders"\n'
        'grant_ref = "FL-ENT-2026-0412"\n'
        'expires = "2027-06-30"\n'
        'verify_env = "FASTLED_ATTESTATION_SIG"\n',
        encoding="utf8",
    )
    res_comm = evaluate_breadcrumb(load_breadcrumb(f_comm), as_of=date(2026, 12, 23))
    assert res_comm.ok and res_comm.verdict == "clear"

    # Expired commercial permission -> violation
    res_exp = evaluate_breadcrumb(load_breadcrumb(f_comm), as_of=date(2027, 7, 1))
    assert not res_exp.ok and res_exp.verdict == "violation"

    # Reject steward claiming waiver authority (§10.1)
    f_steward = tmp_path / "steward.toml"
    f_steward.write_text(
        f_comm.read_text(encoding="utf8").replace(
            'grantor = "FastLED Copyright Holders"', 'grantor = "FastLED/license steward"'
        ),
        encoding="utf8",
    )
    res_steward = evaluate_breadcrumb(load_breadcrumb(f_steward), as_of=date(2026, 12, 23))
    assert not res_steward.ok and any("10.1" in e for e in res_steward.errors)

    # Reject embedded private keys / secrets in git
    f_secret = tmp_path / "secret.toml"
    f_secret.write_text(
        f_comm.read_text(encoding="utf8")
        + '\n# -----BEGIN PRIVATE KEY-----\n',
        encoding="utf8",
    )
    with pytest.raises(ValueError, match="secret|private key"):
        load_breadcrumb(f_secret)


@pytest.mark.skipif(not _has_lean(), reason="Lean 4.29.1 not installed on this runner")
def test_check_compliance_cli_projects_into_lean_attestation_query(tmp_path: Path) -> None:
    f_up = tmp_path / ".compliance/demo.toml"
    f_up.parent.mkdir(parents=True)
    f_up.write_text(
        'schema_version = 1\n'
        'library = "DemoLib"\n'
        'license_id = "LicenseRef-FastLED-Reciprocal-1.0-rc3"\n'
        'mode = "upstream-disclosed"\n'
        'covered_version = "1.2.0"\n'
        'base_commit = "0123456789abcdef0123456789abcdef01234567"\n'
        'route = "fork"\n'
        'public_url = "https://github.com/acme/DemoLib/tree/v1.2.0"\n'
        'disclosed_date = "2026-06-01"\n'
        'monetization_date = "2026-06-10"\n',
        encoding="utf8",
    )
    proc = subprocess.run(
        [
            "uv",
            "run",
            "--script",
            str(ROOT / "formal/cli.py"),
            "check-compliance",
            str(f_up),
            "--lean",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        timeout=120,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    out = json.loads(proc.stdout)
    assert out["verdict"] == "clear"
    assert out["lean_verified"] is True
    assert out["lean_result"]["scope"] == "rc3.attestation"
