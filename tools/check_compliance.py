#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Validate project-agnostic .compliance/<project>.toml breadcrumbs and verify in Lean 4."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tomllib
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import date
from enum import StrEnum
from pathlib import Path
from typing import Final, cast

ROOT: Final[Path] = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from formal.scenario import ensure_contract_oleans, find_lean  # noqa: E402

ISO_DATE_RE: Final[re.Pattern[str]] = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HEX_COMMIT_RE: Final[re.Pattern[str]] = re.compile(r"^[0-9a-fA-F]{7,40}$")
HEX_SHA256_RE: Final[re.Pattern[str]] = re.compile(r"^[0-9a-fA-F]{64}$")
LICENSE_ID_RE: Final[re.Pattern[str]] = re.compile(r"^LicenseRef-[A-Za-z0-9.-]+$")
FORBIDDEN_SECRET_RE: Final[re.Pattern[str]] = re.compile(
    r"BEGIN\s+(?:RSA\s+|EC\s+|OPENSSH\s+)?PRIVATE\s+KEY|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}",
    re.IGNORECASE,
)
BOT_AUTHOR_RE: Final[re.Pattern[str]] = re.compile(
    r"\[bot\]|copilot|cursor\s*agent|claude|codex|antigravity|dependabot|renovate",
    re.IGNORECASE,
)
STEWARD_GRANTOR_RE: Final[re.Pattern[str]] = re.compile(
    r"fastled/license|license[- ]text\s+steward", re.IGNORECASE
)


class ComplianceMode(StrEnum):
    """Supported commercial compliance attestation modes."""

    UNMODIFIED = "unmodified"
    UPSTREAM_DISCLOSED = "upstream-disclosed"
    COMMERCIAL_PERMISSION = "commercial-permission"


class ComplianceVerdict(StrEnum):
    """Structured compliance check verdict."""

    CLEAR = "clear"
    VIOLATION = "violation"
    REVIEW = "review"
    INVALID = "invalid"


class DisclosureRoute(StrEnum):
    """Upstream disclosure routes recognized by Section 11.3(c)."""

    PULL_REQUEST = "pull_request"
    FORK = "fork"
    PATCH = "patch"
    ALTERNATE = "alternate"

    def to_lean_route(self) -> str:
        mapping: dict[DisclosureRoute, str] = {
            DisclosureRoute.PULL_REQUEST: "pullRequest",
            DisclosureRoute.FORK: "fork",
            DisclosureRoute.PATCH: "patch",
            DisclosureRoute.ALTERNATE: "alternate",
        }
        return mapping[self]


VALID_MODES: Final[frozenset[str]] = frozenset(mode.value for mode in ComplianceMode)
VALID_ROUTES: Final[frozenset[str]] = frozenset(route.value for route in DisclosureRoute)
ALLOWED_KEYS: Final[frozenset[str]] = frozenset(
    {
        "schema_version",
        "library",
        "license_id",
        "mode",
        "covered_version",
        "scope",
        "base_commit",
        "tree_sha256",
        "route",
        "public_url",
        "disclosed_date",
        "monetization_date",
        "grantor",
        "grant_ref",
        "expires",
        "verify_env",
    }
)


@dataclass(frozen=True)
class BreadcrumbResult:
    """Validation outcome for a single compliance breadcrumb."""

    ok: bool
    verdict: ComplianceVerdict
    mode: ComplianceMode | None
    errors: Sequence[str]
    lean_payload: dict[str, object] | None


@dataclass(frozen=True)
class LeanVerification:
    """Decoded JSON verdict and exit status from formal/Main.lean."""

    result: dict[str, object]
    returncode: int


@dataclass(frozen=True)
class CliOptions:
    """Strongly typed CLI options for check_compliance."""

    path: Path | None
    as_of: date
    strict_git: bool
    lean: bool


def _parse_iso(raw: object) -> date | None:
    if not isinstance(raw, str) or not ISO_DATE_RE.match(raw):
        return None
    try:
        return date.fromisoformat(raw)
    except ValueError:
        return None


def _parse_mode(raw: object) -> ComplianceMode | None:
    if not isinstance(raw, str):
        return None
    try:
        return ComplianceMode(raw)
    except ValueError:
        return None


def _parse_route(raw: object) -> DisclosureRoute | None:
    if not isinstance(raw, str):
        return None
    try:
        return DisclosureRoute(raw)
    except ValueError:
        return None


def discover_breadcrumbs(search_root: Path) -> list[Path]:
    """Find .compliance/*.toml (preferred) and root .*-compliance.toml files."""
    found: list[Path] = []
    comp_dir = search_root / ".compliance"
    if comp_dir.is_dir():
        found.extend(sorted(comp_dir.glob("*.toml")))
    found.extend(sorted(search_root.glob(".*-compliance.toml")))
    return found


def load_breadcrumb(path: Path) -> dict[str, object]:
    """Load a compliance breadcrumb TOML file and reject secrets or unknown keys."""
    raw_text = path.read_text(encoding="utf8")
    if FORBIDDEN_SECRET_RE.search(raw_text):
        msg = f"{path}: embedded secret or private key detected; never commit keys or secrets"
        raise ValueError(msg)
    data = cast(dict[str, object], tomllib.loads(raw_text))
    unknown = sorted(set(data) - ALLOWED_KEYS)
    if unknown:
        msg = f"{path}: unexpected breadcrumb field(s): {', '.join(unknown)}"
        raise ValueError(msg)
    return data


def _build_lean_attestation_payload(
    data: Mapping[str, object],
    mode: ComplianceMode,
) -> dict[str, object]:
    if mode is ComplianceMode.UNMODIFIED:
        release: dict[str, object] = {
            "version": 1,
            "work": "unchanged",
            "events": [
                {"version": 1, "day": 10, "activity": "sale", "material": None, "retired": False}
            ],
            "reports": [],
            "upstreamUsable": True,
        }
        authority = "standard"
    elif mode is ComplianceMode.COMMERCIAL_PERMISSION:
        release = {
            "version": 1,
            "work": "modified",
            "events": [
                {"version": 1, "day": 10, "activity": "sale", "material": None, "retired": False}
            ],
            "reports": [],
            "upstreamUsable": True,
        }
        authority = "writtenByAll"
    else:
        route = _parse_route(data.get("route")) or DisclosureRoute.FORK
        disc_d = _parse_iso(data.get("disclosed_date"))
        mon_d = _parse_iso(data.get("monetization_date"))
        if disc_d is not None and mon_d is not None:
            delta = (disc_d - mon_d).days
            sale_day = 100
            report_day = max(0, sale_day + delta)
        else:
            sale_day = 100
            report_day = 100
        release = {
            "version": 1,
            "work": "modified",
            "events": [
                {
                    "version": 1,
                    "day": sale_day,
                    "activity": "sale",
                    "material": None,
                    "retired": False,
                }
            ],
            "reports": [
                {
                    "version": 1,
                    "day": report_day,
                    "route": route.to_lean_route(),
                    "publicAccess": True,
                    "complete": True,
                    "official": route is not DisclosureRoute.ALTERNATE,
                    "exactBase": True,
                    "described": route is DisclosureRoute.PATCH,
                }
            ],
            "upstreamUsable": route is not DisclosureRoute.ALTERNATE,
        }
        authority = "standard"

    return {
        "query": "attestation",
        "release": release,
        "authority": authority,
        "publish": {"authorized": True, "confidential": False, "ready": True},
    }


def _validate_unmodified(data: Mapping[str, object], errors: list[str]) -> None:
    base_commit = data.get("base_commit")
    tree_sha256 = data.get("tree_sha256")
    if not isinstance(base_commit, str) or not HEX_COMMIT_RE.match(base_commit):
        errors.append("unmodified mode requires 7-40 hex base_commit")
    if not isinstance(tree_sha256, str) or not HEX_SHA256_RE.match(tree_sha256):
        errors.append("unmodified mode requires 64-hex tree_sha256")


def _validate_upstream_disclosed(
    data: Mapping[str, object],
    errors: list[str],
) -> ComplianceVerdict:
    verdict = ComplianceVerdict.CLEAR
    base_commit = data.get("base_commit")
    if not isinstance(base_commit, str) or not HEX_COMMIT_RE.match(base_commit):
        errors.append("upstream-disclosed mode requires 7-40 hex base_commit")
    route = _parse_route(data.get("route"))
    if route is None:
        errors.append(f"invalid route: {data.get('route')!r}")
    url = data.get("public_url")
    if not isinstance(url, str) or not url.startswith(("https://", "http://")):
        errors.append("upstream-disclosed mode requires https:// public_url")
    disc_d = _parse_iso(data.get("disclosed_date"))
    if disc_d is None:
        errors.append("upstream-disclosed mode requires ISO disclosed_date")
    mon_raw = data.get("monetization_date")
    if mon_raw is not None:
        mon_d = _parse_iso(mon_raw)
        if mon_d is None:
            errors.append("monetization_date must be ISO YYYY-MM-DD when provided")
        elif disc_d is not None and disc_d > mon_d:
            errors.append(
                f"disclosed_date ({disc_d.isoformat()}) is after "
                + f"monetization_date ({mon_d.isoformat()}) (§11.3(a) violation)"
            )
            verdict = ComplianceVerdict.VIOLATION
    return verdict


def _validate_commercial_permission(
    data: Mapping[str, object],
    *,
    as_of: date,
    errors: list[str],
) -> ComplianceVerdict:
    verdict = ComplianceVerdict.CLEAR
    grantor = data.get("grantor")
    if not isinstance(grantor, str) or not grantor.strip():
        errors.append("commercial-permission requires grantor naming rightsholders (§11.3(g))")
    elif STEWARD_GRANTOR_RE.search(grantor):
        errors.append(
            "FastLED/license text steward holds no commercial waiver authority (§10.1); "
            + "grantor must name the adopting project's rightsholder(s)"
        )
        verdict = ComplianceVerdict.VIOLATION
    grant_ref = data.get("grant_ref")
    if not isinstance(grant_ref, str) or not grant_ref.strip():
        errors.append("commercial-permission requires opaque grant_ref")
    expires = data.get("expires")
    if expires is not None and expires != "none":
        exp_d = _parse_iso(expires)
        if exp_d is None:
            errors.append("expires must be ISO YYYY-MM-DD or 'none'")
        elif as_of > exp_d:
            errors.append(
                f"commercial-permission expired on {exp_d.isoformat()} "
                + f"(as_of={as_of.isoformat()})"
            )
            verdict = ComplianceVerdict.VIOLATION
    return verdict


def evaluate_breadcrumb(data: Mapping[str, object], *, as_of: date) -> BreadcrumbResult:
    """Validate schema and policy invariants for one compliance breadcrumb."""
    errors: list[str] = []
    schema_version = data.get("schema_version")
    if isinstance(schema_version, bool) or schema_version != 1:
        errors.append("schema_version must be 1")
    for req in ("library", "covered_version"):
        val = data.get(req)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"{req} must be a non-empty string")
    lic_id = data.get("license_id")
    if not isinstance(lic_id, str) or not LICENSE_ID_RE.match(lic_id):
        errors.append(f"invalid license_id: {lic_id!r}")

    mode = _parse_mode(data.get("mode"))
    if mode is None:
        errors.append(f"invalid mode: {data.get('mode')!r} (expected one of {sorted(VALID_MODES)})")
        return BreadcrumbResult(False, ComplianceVerdict.INVALID, None, tuple(errors), None)

    verdict = ComplianceVerdict.CLEAR
    if mode is ComplianceMode.UNMODIFIED:
        _validate_unmodified(data, errors)
    elif mode is ComplianceMode.UPSTREAM_DISCLOSED:
        verdict = _validate_upstream_disclosed(data, errors)
    else:
        verdict = _validate_commercial_permission(data, as_of=as_of, errors=errors)

    if errors and verdict is ComplianceVerdict.CLEAR:
        verdict = ComplianceVerdict.INVALID
    payload = (
        _build_lean_attestation_payload(data, mode)
        if not errors or verdict is ComplianceVerdict.VIOLATION
        else None
    )
    return BreadcrumbResult(len(errors) == 0, verdict, mode, tuple(errors), payload)


def check_git_provenance(path: Path) -> str | None:
    """Reject untracked, dirty, or bot-authored breadcrumb files under --strict-git."""
    parent = path.resolve().parent
    status = subprocess.run(
        ["git", "-C", str(parent), "status", "--porcelain", "--", path.name],
        text=True,
        capture_output=True,
        check=False,
    )
    if status.returncode != 0:
        return f"git status failed for {path}: {status.stderr.strip()}"
    if status.stdout.strip():
        return f"breadcrumb {path} has uncommitted or untracked changes (--strict-git)"
    log = subprocess.run(
        ["git", "-C", str(parent), "log", "-1", "--format=%an\n%ae", "--", path.name],
        text=True,
        capture_output=True,
        check=False,
    )
    if log.returncode != 0 or not log.stdout.strip():
        return f"breadcrumb {path} has no git commit history (--strict-git)"
    if BOT_AUTHOR_RE.search(log.stdout):
        return f"breadcrumb {path} was authored by an automated agent/bot (--strict-git)"
    return None


def verify_with_lean(payload: Mapping[str, object]) -> LeanVerification:
    """Run formal/Main.lean against the cached contract .oleans for the attestation query."""
    lean_exe, version_str = find_lean()
    olean_dir = ensure_contract_oleans(lean_exe, version_str)
    receipt_olean = olean_dir / "Receipt.olean"
    env = dict(os.environ)
    existing_lp = env.get("LEAN_PATH", "")
    env["LEAN_PATH"] = f"{olean_dir}{os.pathsep}{existing_lp}" if existing_lp else str(olean_dir)
    if not receipt_olean.is_file():
        tmp_r = olean_dir / f".Receipt.{os.getpid()}.olean"
        rproc = subprocess.run(
            [
                lean_exe,
                "-DwarningAsError=true",
                "-o",
                str(tmp_r),
                str(ROOT / "formal/experiments/rc4_receipt/Receipt.lean"),
            ],
            cwd=ROOT,
            env=env,
            text=True,
            capture_output=True,
            timeout=60,
            check=False,
        )
        if rproc.returncode != 0:
            tmp_r.unlink(missing_ok=True)
            msg = f"Failed to compile Receipt.lean: {rproc.stdout}{rproc.stderr}"
            raise RuntimeError(msg)
        _ = tmp_r.replace(receipt_olean)

    proc = subprocess.run(
        [lean_exe, "--run", str(ROOT / "formal/Main.lean")],
        cwd=ROOT,
        env=env,
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        timeout=60,
        check=False,
    )
    if not proc.stdout.strip():
        msg = f"Lean attestation query failed: {proc.stderr}"
        raise RuntimeError(msg)
    decoded = cast(object, json.loads(proc.stdout.strip()))
    if not isinstance(decoded, dict):
        msg = "Lean attestation query returned non-object JSON"
        raise RuntimeError(msg)
    result: dict[str, object] = {}
    for key, value in decoded.items():  # pyright: ignore[reportUnknownVariableType]
        if not isinstance(key, str):
            msg = "Lean attestation JSON keys must be strings"
            raise RuntimeError(msg)
        result[key] = value
    return LeanVerification(result=result, returncode=proc.returncode)


class _ParsedArgs(argparse.Namespace):
    def __init__(self) -> None:
        super().__init__()
        self.path: str | None = None
        self.as_of: str = date.today().isoformat()
        self.strict_git: bool = False
        self.lean: bool = False


def parse_options(argv: Sequence[str] | None = None) -> CliOptions:
    """Parse CLI arguments into a strongly typed CliOptions object."""
    parser = argparse.ArgumentParser(
        prog="uv run --script formal/cli.py check-compliance",
        description="Validate a .compliance/<project>.toml breadcrumb (optionally via Lean 4).",
    )
    _ = parser.add_argument(
        "path",
        nargs="?",
        help="Path to breadcrumb TOML file (auto-discovers .compliance/*.toml if omitted).",
    )
    _ = parser.add_argument(
        "--as-of",
        default=date.today().isoformat(),
        help="ISO date YYYY-MM-DD.",
    )
    _ = parser.add_argument(
        "--strict-git",
        action="store_true",
        help="Require breadcrumb to be git-committed by a human (non-bot) author.",
    )
    _ = parser.add_argument(
        "--lean",
        action="store_true",
        help="Project normative fields into Lean 4 Main.lean attestation query.",
    )
    parsed = parser.parse_args(
        list(argv) if argv is not None else None,
        namespace=_ParsedArgs(),
    )
    as_of = _parse_iso(parsed.as_of)
    if as_of is None:
        msg = f"invalid --as-of date: {parsed.as_of!r}"
        raise ValueError(msg)
    return CliOptions(
        path=Path(parsed.path) if parsed.path is not None else None,
        as_of=as_of,
        strict_git=parsed.strict_git,
        lean=parsed.lean,
    )


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entrypoint."""
    try:
        options = parse_options(argv)
    except ValueError as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2

    if options.path is not None:
        target = options.path
    else:
        found = discover_breadcrumbs(Path.cwd())
        if not found:
            print(
                json.dumps({"error": "no .compliance/*.toml or .*-compliance.toml found"}),
                file=sys.stderr,
            )
            return 2
        target = found[0]

    if not target.is_file():
        print(json.dumps({"error": f"breadcrumb not found: {target}"}), file=sys.stderr)
        return 2

    try:
        data = load_breadcrumb(target)
        res = evaluate_breadcrumb(data, as_of=options.as_of)
        errors = list(res.errors)
        verdict = res.verdict
        if options.strict_git:
            git_err = check_git_provenance(target)
            if git_err:
                errors.append(git_err)
                verdict = ComplianceVerdict.VIOLATION

        lean_verified = False
        lean_result: dict[str, object] | None = None
        if options.lean and res.lean_payload is not None:
            lean_check = verify_with_lean(res.lean_payload)
            lean_result = lean_check.result
            lean_verified = True
            raw_lean_verdict = lean_result.get("verdict")
            if (
                raw_lean_verdict != ComplianceVerdict.CLEAR.value
                and verdict is ComplianceVerdict.CLEAR
            ):
                verdict = (
                    ComplianceVerdict(raw_lean_verdict)
                    if isinstance(raw_lean_verdict, str)
                    and raw_lean_verdict in {item.value for item in ComplianceVerdict}
                    else ComplianceVerdict.VIOLATION
                )
                errors.append(f"Lean attestation verdict: {verdict.value}")
    except (ValueError, OSError, RuntimeError, tomllib.TOMLDecodeError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2

    ok = len(errors) == 0 and verdict is ComplianceVerdict.CLEAR
    out: dict[str, object] = {
        "file": str(target),
        "mode": res.mode.value if res.mode is not None else "",
        "verdict": verdict.value,
        "ok": ok,
        "errors": errors,
        "lean_verified": lean_verified,
        "lean_result": lean_result,
    }
    print(json.dumps(out, indent=2, sort_keys=True))
    if ok:
        return 0
    if verdict is ComplianceVerdict.REVIEW:
        return 3
    if verdict is ComplianceVerdict.INVALID:
        return 2
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
