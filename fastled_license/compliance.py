"""Offline schema and policy validator for .compliance/<project>.toml breadcrumbs."""

from __future__ import annotations

import re
import tomllib
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import date
from enum import StrEnum
from pathlib import Path
from typing import Final, cast

ISO_DATE_RE: Final[re.Pattern[str]] = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HEX_COMMIT_RE: Final[re.Pattern[str]] = re.compile(r"^[0-9a-fA-F]{7,40}$")
HEX_SHA256_RE: Final[re.Pattern[str]] = re.compile(r"^[0-9a-fA-F]{64}$")
LICENSE_ID_RE: Final[re.Pattern[str]] = re.compile(r"^LicenseRef-[A-Za-z0-9.-]+$")
FORBIDDEN_SECRET_RE: Final[re.Pattern[str]] = re.compile(
    r"BEGIN\s+(?:RSA\s+|EC\s+|OPENSSH\s+)?PRIVATE\s+KEY|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}",
    re.IGNORECASE,
)
STEWARD_GRANTOR_RE: Final[re.Pattern[str]] = re.compile(
    r"fastled/license|license[- ]text\s+steward", re.IGNORECASE
)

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


class ComplianceMode(StrEnum):
    """Supported commercial compliance attestation modes."""

    UNMODIFIED = "unmodified"
    UPSTREAM_DISCLOSED = "upstream-disclosed"
    COMMERCIAL_PERMISSION = "commercial-permission"


class ComplianceVerdict(StrEnum):
    """Structured compliance check verdict."""

    CLEAR = "clear"
    VIOLATION = "violation"
    INVALID = "invalid"


class DisclosureRoute(StrEnum):
    """Upstream disclosure routes recognized by Section 11.3(c)."""

    PULL_REQUEST = "pull_request"
    FORK = "fork"
    PATCH = "patch"
    ALTERNATE = "alternate"


@dataclass(frozen=True)
class BreadcrumbCheck:
    """Validation result for one compliance breadcrumb file."""

    path: Path
    ok: bool
    verdict: ComplianceVerdict
    errors: Sequence[str]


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
    """Find .compliance/*.toml and root .*-compliance.toml files under search_root."""
    found: list[Path] = []
    comp_dir = search_root / ".compliance"
    if comp_dir.is_dir():
        found.extend(sorted(comp_dir.glob("*.toml")))
    found.extend(sorted(search_root.glob(".*-compliance.toml")))
    return found


def _validate_mode_fields(
    data: Mapping[str, object],
    mode: ComplianceMode,
    *,
    as_of: date,
    errors: list[str],
) -> ComplianceVerdict:
    verdict = ComplianceVerdict.CLEAR
    if mode is ComplianceMode.UNMODIFIED:
        base_commit = data.get("base_commit")
        tree_sha256 = data.get("tree_sha256")
        if not isinstance(base_commit, str) or not HEX_COMMIT_RE.match(base_commit):
            errors.append("unmodified mode requires 7-40 hex base_commit")
        if not isinstance(tree_sha256, str) or not HEX_SHA256_RE.match(tree_sha256):
            errors.append("unmodified mode requires 64-hex tree_sha256")
        return verdict

    if mode is ComplianceMode.UPSTREAM_DISCLOSED:
        base_commit = data.get("base_commit")
        if not isinstance(base_commit, str) or not HEX_COMMIT_RE.match(base_commit):
            errors.append("upstream-disclosed mode requires 7-40 hex base_commit")
        if _parse_route(data.get("route")) is None:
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


def validate_breadcrumb_file(path: Path, *, as_of: date | None = None) -> BreadcrumbCheck:
    """Validate one compliance breadcrumb TOML file offline."""
    effective_date = as_of if as_of is not None else date.today()
    try:
        raw_text = path.read_text(encoding="utf-8")
    except OSError as exc:
        return BreadcrumbCheck(path, False, ComplianceVerdict.INVALID, (str(exc),))

    if FORBIDDEN_SECRET_RE.search(raw_text):
        return BreadcrumbCheck(
            path,
            False,
            ComplianceVerdict.VIOLATION,
            ("embedded secret or private key detected; never commit keys or secrets",),
        )

    try:
        data = cast(Mapping[str, object], tomllib.loads(raw_text))
    except tomllib.TOMLDecodeError as exc:
        return BreadcrumbCheck(path, False, ComplianceVerdict.INVALID, (str(exc),))

    errors: list[str] = []
    unknown = sorted(set(data) - ALLOWED_KEYS)
    if unknown:
        errors.append(f"unexpected breadcrumb field(s): {', '.join(unknown)}")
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
        valid = ", ".join(item.value for item in ComplianceMode)
        errors.append(f"invalid mode: {data.get('mode')!r} (expected one of: {valid})")
        return BreadcrumbCheck(path, False, ComplianceVerdict.INVALID, tuple(errors))

    verdict = _validate_mode_fields(data, mode, as_of=effective_date, errors=errors)
    if errors and verdict is ComplianceVerdict.CLEAR:
        verdict = ComplianceVerdict.INVALID
    return BreadcrumbCheck(path, len(errors) == 0, verdict, tuple(errors))


def check_breadcrumbs(root: Path, *, as_of: date | None = None) -> list[BreadcrumbCheck]:
    """Discover and validate all compliance breadcrumbs under root."""
    return [validate_breadcrumb_file(path, as_of=as_of) for path in discover_breadcrumbs(root)]
