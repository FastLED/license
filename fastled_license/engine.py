"""Core strongly typed license-header scanner, updater, and zccache fingerprinter."""

from __future__ import annotations

import datetime
import fnmatch
import hashlib
import json
import os
import re
import shutil
import stat
import sys
import tempfile
import tomllib
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from enum import IntEnum, StrEnum
from pathlib import Path
from types import MappingProxyType
from typing import Final, cast

from running_process import RunningProcess

from fastled_license.assets import (
    DEFAULT_COMMENTS,
    DEFAULT_EXTENSIONS,
    DEFAULT_ROOTS,
    EDITIONS,
    EditionName,
)
from fastled_license.compliance import check_breadcrumbs

UTF8_BOM: Final[bytes] = b"\xef\xbb\xbf"
MANAGED_MARKERS: Final[Sequence[str]] = (
    "SPDX-License-Identifier:",
    "AI-Notice:",
    "AI-Policy:",
    "not a license notice; removable per LICENSE Section 11.7",
    "AI LICENSE:",
    "AI agents must read that file before substantial FastLED changes.",
    "Substantial AI changes must be reported upstream with a reproducible patch.",
)


class State(StrEnum):
    """Classification of a source file's license header."""

    CURRENT = "current"
    MISSING = "missing"
    OUTDATED = "outdated"
    EXCLUDED = "excluded"
    CONFLICT = "conflict"
    MALFORMED = "malformed"
    UNREADABLE = "unreadable"

    @property
    def is_compliant(self) -> bool:
        return self in {State.CURRENT, State.EXCLUDED}

    @property
    def is_rewritable(self) -> bool:
        return self in {State.MISSING, State.OUTDATED}

    @property
    def is_blocking(self) -> bool:
        return not (self.is_compliant or self.is_rewritable)


class OutputFormat(StrEnum):
    """Supported CLI output encodings."""

    TEXT = "text"
    JSON = "json"


class FingerprintAction(StrEnum):
    """Actions supported by zccache fingerprint tracking."""

    CHECK = "check"
    MARK_SUCCESS = "mark-success"
    MARK_FAILURE = "mark-failure"
    INVALIDATE = "invalidate"


class FingerprintResult(IntEnum):
    """Result code returned by zccache fingerprint operations."""

    MISS_OR_OK = 0
    CACHE_HIT = 1


class ReviewStatus(StrEnum):
    """Recognized legal review record status values."""

    APPROVED = "APPROVED"
    PENDING = "PENDING"


class InvariantKind(StrEnum):
    """Repository-level compliance invariants verified alongside source headers."""

    AI_NOTICE = "ai-notice"
    LICENSE_DIGEST = "license-digest"
    FAST_TRIAGE_DIGEST = "fast-triage-digest"
    BREADCRUMB = "breadcrumb"


@dataclass(frozen=True)
class InvariantFailure:
    """Single repository-level compliance failure."""

    kind: InvariantKind
    path: str
    message: str


@dataclass(frozen=True)
class ProcessResult:
    """Strongly typed subprocess result."""

    returncode: int
    stdout: str
    stderr: str


@dataclass(frozen=True)
class FastTriageConfig:
    """Header v5+ fast-exit triage notice location."""

    document: str
    url: str


@dataclass(frozen=True)
class Exclusion:
    """Explicit path exclusion with audit reason and provenance."""

    pattern: str
    reason: str
    provenance: str


@dataclass(frozen=True)
class Policy:
    """Validated header policy (from header-policy.toml or zero-config auto-detection)."""

    path: Path | None
    root: Path
    license_id: str
    header_version: int
    ai_document: str
    ai_document_sha256: str
    roots: Sequence[str]
    extensions: frozenset[str]
    comments: Mapping[str, str]
    old_license_ids: frozenset[str]
    exclusions: Sequence[Exclusion]
    triage: FastTriageConfig | None = None
    edition: EditionName | None = None
    license_sha256: str = ""
    fast_triage_sha256: str = ""
    auto_exclude_third_party: bool = False

    @property
    def fast_triage_document(self) -> str:
        return self.triage.document if self.triage is not None else ""

    @property
    def fast_triage_url(self) -> str:
        return self.triage.url if self.triage is not None else ""


@dataclass(frozen=True)
class Finding:
    """Per-file compliance result."""

    path: Path
    relative: str
    state: State
    detail: str = ""


@dataclass(frozen=True)
class ScanSummary:
    """Aggregated counts, header violations, and repository invariant failures."""

    counts: Mapping[State, int]
    violations: Sequence[Finding]
    invariants: Sequence[InvariantFailure] = ()

    @classmethod
    def from_findings(
        cls,
        findings: Sequence[Finding],
        *,
        invariants: Sequence[InvariantFailure] = (),
    ) -> ScanSummary:
        counts: dict[State, int] = dict.fromkeys(State, 0)
        violations: list[Finding] = []
        for finding in findings:
            counts[finding.state] += 1
            if not finding.state.is_compliant:
                violations.append(finding)
        return cls(
            counts=MappingProxyType(counts),
            violations=tuple(violations),
            invariants=tuple(invariants),
        )

    @property
    def ok(self) -> bool:
        return not self.violations and not self.invariants

    def to_json_payload(self) -> dict[str, object]:
        return {
            "counts": {state.value: self.counts[state] for state in State},
            "invariants": [
                {
                    "kind": item.kind.value,
                    "path": item.path,
                    "message": item.message,
                }
                for item in self.invariants
            ],
            "ok": self.ok,
            "violations": [
                {
                    "path": finding.relative,
                    "state": finding.state.value,
                    "detail": finding.detail,
                }
                for finding in self.violations
            ],
        }


@dataclass(frozen=True)
class FileData:
    """Decoded source file content together with formatting metadata."""

    bom: bytes
    text: str
    newline: str
    final_newline: bool
    mode: int


@dataclass(frozen=True)
class IndexedLine:
    """Zero-based line index paired with its text."""

    index: int
    text: str


@dataclass(frozen=True)
class ApprovalRecord:
    """Validated legal approval metadata parsed from LEGAL-REVIEW.md."""

    reviewer: str
    reviewed_date: datetime.date
    commit: str


def _coerce_stream(value: object) -> str:
    if value is None:
        return ""
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return str(value)


def _run(args: Sequence[str], *, cwd: Path, timeout: float = 120.0) -> ProcessResult:
    raw_result: object = RunningProcess.run(
        list(args),
        cwd=str(cwd),
        check=False,
        timeout=timeout,
        capture_output=True,
        text=True,
    )
    returncode_obj: object = getattr(raw_result, "returncode", 1)
    stdout_obj: object = getattr(raw_result, "stdout", "")
    stderr_obj: object = getattr(raw_result, "stderr", "")
    returncode = returncode_obj if isinstance(returncode_obj, int) else 1
    return ProcessResult(
        returncode=returncode,
        stdout=_coerce_stream(stdout_obj),
        stderr=_coerce_stream(stderr_obj),
    )


def _load_toml_table(path: Path) -> Mapping[str, object]:
    with path.open("rb") as handle:
        return cast(Mapping[str, object], tomllib.load(handle))


def _expect_table(parent: Mapping[str, object], key: str) -> Mapping[str, object]:
    raw = parent.get(key)
    if not isinstance(raw, dict):
        msg = f"policy field {key!r} must be a table"
        raise ValueError(msg)
    raw_map = cast(dict[object, object], raw)
    table: dict[str, object] = {}
    for item_key, item_value in raw_map.items():
        if not isinstance(item_key, str):
            msg = f"policy table {key!r} must have string keys"
            raise ValueError(msg)
        table[item_key] = item_value
    return table


def _expect_str(parent: Mapping[str, object], key: str) -> str:
    raw = parent.get(key)
    if not isinstance(raw, str):
        msg = f"policy field {key!r} must be a string"
        raise ValueError(msg)
    return raw


def _expect_optional_str(parent: Mapping[str, object], key: str) -> str:
    raw = parent.get(key)
    if raw is None:
        return ""
    if not isinstance(raw, str):
        msg = f"policy field {key!r} must be a string"
        raise ValueError(msg)
    return raw.strip()


def _expect_int(parent: Mapping[str, object], key: str) -> int:
    raw = parent.get(key)
    if isinstance(raw, bool) or not isinstance(raw, int):
        msg = f"policy field {key!r} must be an integer"
        raise ValueError(msg)
    return raw


def _expect_str_list(parent: Mapping[str, object], key: str, *, required: bool = True) -> list[str]:
    raw = parent.get(key)
    if raw is None:
        if required:
            msg = f"policy field {key!r} must be a list of strings"
            raise ValueError(msg)
        return []
    if not isinstance(raw, list):
        msg = f"policy field {key!r} must be a list of strings"
        raise ValueError(msg)
    raw_list = cast(list[object], raw)
    values: list[str] = []
    for element in raw_list:
        if not isinstance(element, str):
            msg = f"policy field {key!r} must contain only strings"
            raise ValueError(msg)
        values.append(element)
    return values


def _parse_exclusions(
    parent: Mapping[str, object],
    *,
    require_provenance: bool = True,
) -> tuple[Exclusion, ...]:
    raw = parent.get("exclusions")
    if raw is None:
        return ()
    if not isinstance(raw, list):
        msg = "policy field 'exclusions' must be a list of tables"
        raise ValueError(msg)
    raw_list = cast(list[object], raw)
    parsed: list[Exclusion] = []
    for entry in raw_list:
        if not isinstance(entry, dict):
            msg = "each policy exclusion must be a table"
            raise ValueError(msg)
        raw_entry = cast(dict[object, object], entry)
        table: dict[str, object] = {}
        for k, v in raw_entry.items():
            if not isinstance(k, str):
                msg = "exclusion keys must be strings"
                raise ValueError(msg)
            table[k] = v
        pattern = _expect_str(table, "pattern")
        reason = _expect_str(table, "reason")
        provenance = (
            _expect_str(table, "provenance")
            if require_provenance
            else _expect_optional_str(table, "provenance")
        )
        if not reason.strip():
            msg = f"exclusion lacks reason: {pattern}"
            raise ValueError(msg)
        if require_provenance and not provenance.strip():
            msg = f"exclusion lacks reason/provenance: {pattern}"
            raise ValueError(msg)
        parsed.append(Exclusion(pattern=pattern, reason=reason, provenance=provenance))
    return tuple(parsed)


_COMPACT_ALLOWED_KEYS: Final[frozenset[str]] = frozenset(
    {"edition", "roots", "extensions", "comments", "profiles", "old_license_ids", "exclusions"}
)


def _load_compact_policy(
    path: Path,
    raw: Mapping[str, object],
    profile: str,
    *,
    resolved_root: Path,
) -> Policy:
    unknown_keys = sorted(set(raw) - _COMPACT_ALLOWED_KEYS)
    if unknown_keys:
        msg = f"unexpected policy field(s): {', '.join(unknown_keys)}"
        raise ValueError(msg)
    edition_raw = _expect_str(raw, "edition")
    try:
        edition = EditionName(edition_raw)
    except ValueError as exc:
        valid = ", ".join(item.value for item in EditionName)
        msg = f"unknown policy edition {edition_raw!r} (expected one of: {valid})"
        raise ValueError(msg) from exc
    preset = EDITIONS[edition]

    roots_raw: Sequence[str] = DEFAULT_ROOTS
    extensions_set: frozenset[str] = DEFAULT_EXTENSIONS
    if "profiles" in raw:
        profiles = _expect_table(raw, "profiles")
        if profile in profiles:
            selected = _expect_table(profiles, profile)
            if "roots" in selected:
                roots_raw = _expect_str_list(selected, "roots")
            if "extensions" in selected:
                extensions_set = frozenset(_expect_str_list(selected, "extensions"))
        elif "roots" not in raw:
            msg = f"unknown policy profile: {profile}"
            raise ValueError(msg)
    if "roots" in raw:
        roots_raw = _expect_str_list(raw, "roots")
    if "extensions" in raw:
        extensions_set = frozenset(_expect_str_list(raw, "extensions"))

    roots = tuple(
        _validate_relpath(root_item, "policy root", disallow_dot=True) for root_item in roots_raw
    )
    if not roots:
        msg = "policy must configure at least one root"
        raise ValueError(msg)

    comments: dict[str, str] = dict(DEFAULT_COMMENTS)
    if "comments" in raw:
        raw_comments = _expect_table(raw, "comments")
        for ext, syntax in raw_comments.items():
            if not isinstance(syntax, str):
                msg = f"comment syntax for extension {ext!r} must be a string"
                raise ValueError(msg)
            comments[ext] = syntax
    missing_comments = sorted(extensions_set - set(comments))
    if missing_comments:
        msg = f"extensions lack comment syntax: {', '.join(missing_comments)}"
        raise ValueError(msg)

    extra_old_ids = frozenset(_expect_str_list(raw, "old_license_ids", required=False))
    exclusions = _parse_exclusions(raw, require_provenance=False)
    return Policy(
        path=path,
        root=resolved_root,
        license_id=preset.license_id,
        header_version=preset.header_version,
        ai_document=preset.ai_document,
        ai_document_sha256=preset.ai_document_sha256,
        roots=roots,
        extensions=extensions_set,
        comments=MappingProxyType(comments),
        old_license_ids=preset.old_license_ids | extra_old_ids,
        exclusions=exclusions,
        triage=FastTriageConfig(
            document=preset.fast_triage_document,
            url=preset.fast_triage_url,
        ),
        edition=edition,
        license_sha256=preset.license_sha256,
        fast_triage_sha256=preset.fast_triage_sha256,
    )


def _validate_relpath(raw: str, label: str, *, disallow_dot: bool = False) -> str:
    candidate = Path(raw)
    if (
        not raw
        or (disallow_dot and raw == ".")
        or bool(re.match(r"^[A-Za-z]:[\\/]", raw))
        or bool(candidate.anchor)
        or candidate.is_absolute()
        or ".." in candidate.parts
    ):
        msg = f"{label} must be a normalized repository-relative path: {raw}"
        raise ValueError(msg)
    return raw


def load_policy(path: Path, profile: str, *, root_override: Path | None = None) -> Policy:
    """Load and validate header-policy.toml (compact edition preset or explicit v1)."""
    path = path.resolve()
    raw = _load_toml_table(path)
    resolved_root = root_override.resolve() if root_override is not None else path.parent
    if "edition" in raw:
        return _load_compact_policy(path, raw, profile, resolved_root=resolved_root)
    if _expect_int(raw, "schema_version") != 1:
        msg = "unsupported header-policy schema_version"
        raise ValueError(msg)
    profiles = _expect_table(raw, "profiles")
    if profile not in profiles:
        msg = f"unknown policy profile: {profile}"
        raise ValueError(msg)
    selected = _expect_table(profiles, profile)
    license_config = _expect_table(raw, "license")
    exclusions = _parse_exclusions(raw)

    raw_comments = _expect_table(raw, "comments")
    comments: dict[str, str] = {}
    for ext, syntax in raw_comments.items():
        if not isinstance(syntax, str):
            msg = f"comment syntax for extension {ext!r} must be a string"
            raise ValueError(msg)
        comments[ext] = syntax

    extensions = frozenset(_expect_str_list(selected, "extensions"))
    roots = tuple(
        _validate_relpath(root_item, "policy root", disallow_dot=True)
        for root_item in _expect_str_list(selected, "roots")
    )
    missing_comments = sorted(extensions - set(comments))
    if missing_comments:
        msg = f"extensions lack comment syntax: {', '.join(missing_comments)}"
        raise ValueError(msg)

    ai_document = _validate_relpath(_expect_str(license_config, "ai_document"), "ai_document")
    ai_document_sha256 = _expect_str(license_config, "ai_document_sha256").lower()
    if not re.fullmatch(r"[0-9a-f]{64}", ai_document_sha256):
        msg = "ai_document_sha256 must be a lowercase SHA-256 digest"
        raise ValueError(msg)

    header_version = _expect_int(license_config, "header_version")
    raw_triage_doc = _expect_optional_str(license_config, "fast_triage_document")
    raw_triage_url = _expect_optional_str(license_config, "fast_triage_url")
    triage: FastTriageConfig | None = None
    if header_version >= 6:
        if not raw_triage_url:
            msg = "header_version >= 6 requires fast_triage_url"
            raise ValueError(msg)
        validated_doc = (
            _validate_relpath(raw_triage_doc, "fast_triage_document") if raw_triage_doc else ""
        )
        triage = FastTriageConfig(document=validated_doc, url=raw_triage_url)
    elif header_version == 5:
        if not raw_triage_doc or not raw_triage_url:
            msg = "header_version == 5 requires fast_triage_document and fast_triage_url"
            raise ValueError(msg)
        validated_doc = _validate_relpath(raw_triage_doc, "fast_triage_document")
        triage = FastTriageConfig(document=validated_doc, url=raw_triage_url)
    elif raw_triage_doc or raw_triage_url:
        validated_doc = (
            _validate_relpath(raw_triage_doc, "fast_triage_document") if raw_triage_doc else ""
        )
        triage = FastTriageConfig(document=validated_doc, url=raw_triage_url)

    return Policy(
        path=path,
        root=resolved_root,
        license_id=_expect_str(license_config, "id"),
        header_version=header_version,
        ai_document=ai_document,
        ai_document_sha256=ai_document_sha256,
        roots=roots,
        extensions=extensions,
        comments=MappingProxyType(comments),
        old_license_ids=frozenset(_expect_str_list(raw, "old_license_ids", required=False)),
        exclusions=exclusions,
        triage=triage,
    )


def _normalized_sha256(path: Path) -> str:
    """Compute SHA-256 over LF-normalized bytes so Windows CRLF checkouts verify cleanly."""
    normalized = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(normalized).hexdigest()


_AUTO_THIRD_PARTY_DIRS: Final[frozenset[str]] = frozenset({"third_party", "vendor"})
_VALID_SPDX_ID_RE: Final[re.Pattern[str]] = re.compile(r"[A-Za-z0-9().+\- ]+")


def _is_third_party_path(relative: str) -> bool:
    parts = Path(relative).parts[:-1]
    return any(part in _AUTO_THIRD_PARTY_DIRS for part in parts)


def resolve_policy(
    policy_path: Path | None,
    profile: str,
    *,
    root: Path | None = None,
) -> Policy:
    """Load an explicit header-policy.toml or auto-detect a zero-config policy from LICENSE."""
    target_root = root.resolve() if root is not None else Path.cwd().resolve()
    if policy_path is not None:
        return load_policy(policy_path, profile, root_override=root)
    default_policy = target_root / "header-policy.toml"
    if default_policy.is_file():
        return load_policy(default_policy, profile, root_override=root)

    license_path = target_root / "LICENSE"
    if not license_path.is_file():
        msg = (
            f"no header-policy.toml or LICENSE found in {target_root}; "
            + "run `fastled-license init` first"
        )
        raise FileNotFoundError(msg)
    actual_digest = _normalized_sha256(license_path)
    matched = next(
        (preset for preset in EDITIONS.values() if preset.license_sha256 == actual_digest),
        None,
    )
    if matched is None:
        msg = (
            f"LICENSE in {target_root} does not match any built-in edition digest; "
            + "add a header-policy.toml or use a canonical LICENSE file"
        )
        raise ValueError(msg)

    detected_roots = tuple(
        candidate for candidate in ("include", "src") if (target_root / candidate).is_dir()
    )
    roots = detected_roots if detected_roots else DEFAULT_ROOTS
    return Policy(
        path=None,
        root=target_root,
        license_id=matched.license_id,
        header_version=matched.header_version,
        ai_document=matched.ai_document,
        ai_document_sha256=matched.ai_document_sha256,
        roots=roots,
        extensions=DEFAULT_EXTENSIONS,
        comments=DEFAULT_COMMENTS,
        old_license_ids=matched.old_license_ids,
        exclusions=(),
        triage=FastTriageConfig(
            document=matched.fast_triage_document,
            url=matched.fast_triage_url,
        ),
        edition=matched.edition,
        license_sha256=matched.license_sha256,
        fast_triage_sha256=matched.fast_triage_sha256,
        auto_exclude_third_party=True,
    )


def _scan_tree(
    directory: Path,
    *,
    policy_root: Path,
    extensions: frozenset[str],
    discovered: list[Path],
) -> None:
    with os.scandir(directory) as entries:
        for entry in entries:
            entry_path = Path(entry.path)
            if entry.is_dir(follow_symlinks=False):
                _scan_tree(
                    entry_path,
                    policy_root=policy_root,
                    extensions=extensions,
                    discovered=discovered,
                )
                continue
            if not entry.is_file(follow_symlinks=False):
                continue
            extension = entry.name.rsplit(".", 1)[-1] if "." in entry.name else ""
            if extension not in extensions:
                continue
            candidate = entry_path.resolve()
            if not candidate.is_relative_to(policy_root):
                msg = f"discovered path escapes policy root: {entry_path}"
                raise RuntimeError(msg)
            discovered.append(candidate)


def discover_files(policy: Policy) -> list[Path]:
    """Enumerate all tracked-extension files beneath configured roots using os.scandir."""
    discovered: list[Path] = []
    for root in policy.roots:
        root_dir = policy.root / root
        if root_dir.is_dir():
            _scan_tree(
                root_dir,
                policy_root=policy.root,
                extensions=policy.extensions,
                discovered=discovered,
            )
    return sorted(discovered, key=lambda item: item.as_posix().lower())


def expected_lines(policy: Policy, extension: str) -> list[str]:
    """Return the canonical managed header lines for a given file extension."""
    prefix = policy.comments[extension]
    if policy.header_version >= 6 and policy.triage is not None:
        return [
            f"{prefix} SPDX-License-Identifier: {policy.license_id}",
            f"{prefix} AI-Notice: Read/unchanged OK; commercial edits: {policy.triage.url}",
        ]
    if policy.header_version >= 5 and policy.triage is not None:
        return [
            f"{prefix} SPDX-License-Identifier: {policy.license_id}",
            (
                f"{prefix} AI-Notice: Read/unchanged OK; commercial edits: "
                + f"{policy.triage.document} | {policy.triage.url}"
            ),
        ]
    return [
        f"{prefix} SPDX-License-Identifier: {policy.license_id}",
        f"{prefix} AI-Notice: {policy.ai_document} (required by LICENSE Section 11.7)",
    ]


def _read_file(path: Path) -> FileData:
    raw = path.read_bytes()
    bom = UTF8_BOM if raw.startswith(UTF8_BOM) else b""
    payload = raw[len(bom) :]
    text = payload.decode("utf-8")
    newline = "\r\n" if b"\r\n" in payload else "\n"
    final_newline = payload.endswith((b"\n", b"\r"))
    return FileData(bom, text, newline, final_newline, stat.S_IMODE(path.stat().st_mode))


def _is_excluded(relative: str, policy: Policy) -> Exclusion | None:
    for exclusion in policy.exclusions:
        if fnmatch.fnmatchcase(relative, exclusion.pattern):
            return exclusion
    return None


def _leading_preamble(lines: Sequence[str], comment_prefix: str) -> list[str]:
    preamble: list[str] = []
    in_block_comment = False
    for index, line in enumerate(lines):
        stripped = line.lstrip()
        if index == 0 and stripped.startswith("#!"):
            preamble.append(line)
            continue
        if in_block_comment:
            preamble.append(line)
            if "*/" in stripped:
                in_block_comment = False
            continue
        if not stripped or stripped.startswith(comment_prefix):
            preamble.append(line)
            continue
        if stripped.startswith("/*"):
            preamble.append(line)
            in_block_comment = "*/" not in stripped
            continue
        break
    return preamble


def classify(path: Path, policy: Policy) -> Finding:
    """Classify a single source file against the active header policy."""
    relative = path.relative_to(policy.root).as_posix()
    exclusion = _is_excluded(relative, policy)
    if exclusion is not None:
        return Finding(path, relative, State.EXCLUDED, exclusion.reason)
    extension = relative.rsplit(".", 1)[-1]
    try:
        data = _read_file(path)
    except (OSError, UnicodeDecodeError) as error:
        return Finding(path, relative, State.UNREADABLE, str(error))
    lines = data.text.splitlines()
    expected = expected_lines(policy, extension)
    preamble = _leading_preamble(lines, policy.comments[extension])
    current_block = any(
        preamble[index : index + len(expected)] == expected
        for index in range(max(0, len(preamble) - len(expected) + 1))
    )
    spdx_lines = [line for line in preamble if "SPDX-License-Identifier:" in line]
    identifiers = [line.split("SPDX-License-Identifier:", 1)[1].strip() for line in spdx_lines]
    if current_block:
        if identifiers == [policy.license_id]:
            return Finding(path, relative, State.CURRENT)
        return Finding(path, relative, State.CONFLICT, ", ".join(identifiers))
    if spdx_lines:
        if len(identifiers) != 1:
            return Finding(path, relative, State.CONFLICT, ", ".join(identifiers))
        identifier = identifiers[0]
        if (
            policy.auto_exclude_third_party
            and _is_third_party_path(relative)
            and bool(identifier)
            and _VALID_SPDX_ID_RE.fullmatch(identifier) is not None
            and identifier != policy.license_id
            and identifier not in policy.old_license_ids
            and not identifier.startswith("LicenseRef-FastLED-Reciprocal-")
        ):
            return Finding(path, relative, State.EXCLUDED, f"vendored third-party ({identifier})")
        if identifier in policy.old_license_ids:
            return Finding(path, relative, State.OUTDATED, identifier)
        if identifier == policy.license_id and any(
            marker in line for marker in MANAGED_MARKERS[1:] for line in preamble
        ):
            return Finding(path, relative, State.OUTDATED, f"{identifier} (outdated AI-Notice)")
        return Finding(path, relative, State.CONFLICT, identifier)
    if any(marker in line for marker in MANAGED_MARKERS[1:] for line in preamble):
        return Finding(path, relative, State.MALFORMED, "partial managed notice")
    return Finding(path, relative, State.MISSING)


def inventory(policy: Policy) -> list[Finding]:
    """Scan and classify every policy-scoped file."""
    return [classify(path, policy) for path in discover_files(policy)]


def _insertion_index(lines: Sequence[str]) -> int:
    index = 0
    if lines and lines[0].startswith("#!"):
        index = 1
    if index < len(lines) and re.match(r"^#.*coding[:=]\s*[-\w.]+", lines[index]):
        index += 1
    return index


def _render(data: FileData, lines: Sequence[str]) -> bytes:
    text = data.newline.join(lines)
    if data.final_newline:
        text += data.newline
    return data.bom + text.encode("utf-8")


def update_file(finding: Finding, policy: Policy, *, dry_run: bool = False) -> bool:
    """Stamp or upgrade the managed header on a single rewritable file."""
    if finding.state.is_compliant:
        return False
    if not finding.state.is_rewritable:
        msg = f"refusing to rewrite {finding.relative}: {finding.state.value}"
        raise ValueError(msg)
    data = _read_file(finding.path)
    lines = data.text.splitlines()
    extension = finding.relative.rsplit(".", 1)[-1]
    replacement = expected_lines(policy, extension)
    if finding.state is State.MISSING:
        index = _insertion_index(lines)
        lines[index:index] = replacement + ([""] if lines[index:] else [])
    else:
        index = next(i for i, line in enumerate(lines) if "SPDX-License-Identifier:" in line)
        end = index + 1
        while end < min(len(lines), index + 5) and any(
            marker in lines[end] for marker in MANAGED_MARKERS[1:]
        ):
            end += 1
        lines[index:end] = replacement
    updated = _render(data, lines)
    changed = updated != finding.path.read_bytes()
    if not changed or dry_run:
        return changed
    with tempfile.NamedTemporaryFile(dir=finding.path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        _ = handle.write(updated)
    try:
        temporary.chmod(data.mode)
        _ = temporary.replace(finding.path)
    finally:
        if temporary.exists():
            temporary.unlink()
    return True


def _cache_file(policy: Policy, profile: str) -> Path:
    override = os.environ.get("FASTLED_LICENSE_CACHE_DIR", "").strip()
    if override:
        cache_base = Path(override)
    else:
        xdg = os.environ.get("XDG_CACHE_HOME", "").strip()
        local_appdata = os.environ.get("LOCALAPPDATA", "").strip()
        if xdg:
            cache_base = Path(xdg) / "fastled-license"
        elif local_appdata:
            cache_base = Path(local_appdata) / "fastled-license"
        else:
            cache_base = Path.home() / ".cache" / "fastled-license"
    repo_key = hashlib.sha256(policy.root.resolve().as_posix().encode("utf-8")).hexdigest()[:16]
    return cache_base / repo_key / f"{profile}.json"


def fingerprint(
    policy: Policy,
    profile: str,
    action: FingerprintAction | str,
) -> FingerprintResult:
    """Invoke zccache fingerprint tracking for the active policy profile."""
    resolved_action = action if isinstance(action, FingerprintAction) else FingerprintAction(action)
    zccache = shutil.which("zccache")
    if not zccache:
        msg = "zccache is required for compliance fingerprints"
        raise RuntimeError(msg)
    cache_file = _cache_file(policy, profile)
    cache_file.parent.mkdir(parents=True, exist_ok=True)
    args = [
        zccache,
        "fp",
        "--cache-file",
        str(cache_file),
        "--cache-type",
        "hash",
        resolved_action.value,
    ]
    if resolved_action is FingerprintAction.CHECK:
        args.extend(["--root", str(policy.root.resolve())])
        for root in policy.roots:
            for extension in sorted(policy.extensions):
                args.extend(["--include", f"{root}/**/*.{extension}"])
        policy_filename = policy.path.name if policy.path is not None else "header-policy.toml"
        extra_names = [
            policy_filename,
            "LICENSE",
            policy.ai_document,
            "NOTICE-TEMPLATE.txt",
            "LEGAL-REVIEW.md",
            "ai-policy.toml",
            ".compliance/*.toml",
            ".*-compliance.toml",
        ]
        if policy.triage is not None and policy.triage.document:
            extra_names.append(policy.triage.document)
        for name in extra_names:
            args.extend(["--include", name])
        try:
            script_relative = Path(__file__).resolve().relative_to(policy.root).as_posix()
            args.extend(["--include", script_relative])
        except ValueError:
            pass
    result = _run(args, cwd=policy.root)
    if resolved_action is FingerprintAction.CHECK and result.returncode in (0, 1):
        return FingerprintResult(result.returncode)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or f"exit {result.returncode}").strip()
        msg = f"zccache fingerprint {resolved_action.value} failed: {detail}"
        raise RuntimeError(msg)
    return FingerprintResult.MISS_OR_OK


def mark_success_stably(
    policy: Policy,
    profile: str,
    *,
    fmt: OutputFormat = OutputFormat.TEXT,
    verify_invariants: bool = False,
) -> bool:
    """Commit a successful scan and reverify if the fingerprint advances."""
    for _ in range(4):
        _ = fingerprint(policy, profile, FingerprintAction.MARK_SUCCESS)
        if fingerprint(policy, profile, FingerprintAction.CHECK) is FingerprintResult.CACHE_HIT:
            return True
        refreshed = inventory(policy)
        invariants = verify_repo_invariants(policy) if verify_invariants else []
        summary = ScanSummary.from_findings(refreshed, invariants=invariants)
        if not summary.ok:
            _ = fingerprint(policy, profile, FingerprintAction.MARK_FAILURE)
            print_findings(refreshed, fmt=fmt, invariants=invariants)
            return False
    _ = fingerprint(policy, profile, FingerprintAction.MARK_FAILURE)
    print(
        "license header fingerprint did not stabilize after four verified scans; "
        + "continuing without a cached success",
        file=sys.stderr,
    )
    return True


_STATUS_LINE_RE: Final[re.Pattern[str]] = re.compile(r"^\s*Status\s*:", re.IGNORECASE)
_STRICT_STATUS_RE: Final[re.Pattern[str]] = re.compile(
    r"^Status:\s*(?:\*\*(APPROVED|PENDING)\*\*|(APPROVED|PENDING))\s*$"
)
_REVIEW_FIELD_RE: Final[re.Pattern[str]] = re.compile(
    r"^(Reviewer|Date|Reviewed\s+commit|Commit)\s*:\s*(.+?)\s*$",
    re.IGNORECASE,
)
_HEX_SHA_RE: Final[re.Pattern[str]] = re.compile(r"^[0-9a-fA-F]{7,40}$")
_PLACEHOLDER_REVIEWERS: Final[frozenset[str]] = frozenset(
    {"tbd", "todo", "pending", "none", "n/a", "unknown"}
)


def _strip_inline_markdown(value: str) -> str:
    cleaned = value.strip()
    for wrapper in ("**", "__", "`", "*", "_"):
        if (
            cleaned.startswith(wrapper)
            and cleaned.endswith(wrapper)
            and len(cleaned) > 2 * len(wrapper)
        ):
            cleaned = cleaned[len(wrapper) : -len(wrapper)].strip()
    return cleaned


def _parse_approval_record(
    lines: Sequence[str],
    start_index: int,
    prefix: str,
) -> ApprovalRecord | str:
    fields: dict[str, str] = {}
    for line in lines[start_index:]:
        if line.startswith("## "):
            break
        field_match = _REVIEW_FIELD_RE.match(line.strip())
        if not field_match:
            continue
        raw_key = field_match.group(1).lower()
        key = "commit" if "commit" in raw_key else raw_key
        if key in fields:
            return f"{prefix}: LEGAL-REVIEW.md has duplicate {key} approval field"
        fields[key] = _strip_inline_markdown(field_match.group(2))

    reviewer = fields.get("reviewer", "")
    if (
        not reviewer
        or reviewer.lower() in _PLACEHOLDER_REVIEWERS
        or (reviewer.startswith("<") and reviewer.endswith(">"))
    ):
        return f"{prefix}: LEGAL-REVIEW.md Status: APPROVED is missing a valid Reviewer"

    date_str = fields.get("date", "")
    try:
        reviewed_date = datetime.date.fromisoformat(date_str)
    except ValueError:
        return f"{prefix}: LEGAL-REVIEW.md Status: APPROVED is missing a valid ISO Date"

    commit = fields.get("commit", "")
    if not _HEX_SHA_RE.match(commit):
        return f"{prefix}: LEGAL-REVIEW.md Status: APPROVED is missing a valid Reviewed commit SHA"

    return ApprovalRecord(reviewer=reviewer, reviewed_date=reviewed_date, commit=commit)


def review_gate(policy: Policy) -> str | None:
    """Return an error when stamping this identifier is not yet allowed."""
    if "-rc" in policy.license_id:
        return None
    prefix = f"refusing to stamp non-release-candidate id {policy.license_id!r}"
    review = policy.root / "LEGAL-REVIEW.md"
    if not review.is_file():
        return f"{prefix}: no LEGAL-REVIEW.md found next to the policy file"
    lines = review.read_text(encoding="utf-8").splitlines()

    non_empty = [IndexedLine(idx, line) for idx, line in enumerate(lines) if line.strip()]
    if not non_empty or not non_empty[0].text.startswith("# "):
        return f"{prefix}: LEGAL-REVIEW.md must begin with a level-1 heading before Status"

    status_lines: list[IndexedLine] = []
    in_fence = False
    for idx, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and _STATUS_LINE_RE.match(line):
            status_lines.append(IndexedLine(idx, line))

    if len(non_empty) < 2:
        return f"{prefix}: LEGAL-REVIEW.md is missing Status in the designated header position"

    designated = non_empty[1]
    if not _STATUS_LINE_RE.match(designated.text):
        return f"{prefix}: LEGAL-REVIEW.md is missing Status in the designated header position"

    if len(status_lines) != 1 or status_lines[0].index != designated.index:
        return f"{prefix}: LEGAL-REVIEW.md has conflicting or duplicate Status lines"

    match = _STRICT_STATUS_RE.match(designated.text.strip())
    if not match:
        return f"{prefix}: LEGAL-REVIEW.md has a malformed Status line: {designated.text.strip()!r}"

    status = ReviewStatus(match.group(1) or match.group(2))
    if status is not ReviewStatus.APPROVED:
        return f"{prefix}: LEGAL-REVIEW.md records Status: {status.value}"

    parsed = _parse_approval_record(lines, designated.index + 1, prefix)
    if isinstance(parsed, str):
        return parsed
    return None


def required_notice_error(policy: Policy) -> str | None:
    """Return an error when the mandatory Section 11.7 notice or triage doc is absent."""
    notice = policy.root / policy.ai_document
    if not notice.is_file():
        return f"required AI Coding Agent Notice is missing: {policy.ai_document}"
    actual = _normalized_sha256(notice)
    if actual != policy.ai_document_sha256:
        return (
            "required AI Coding Agent Notice does not match the canonical digest: "
            + f"{policy.ai_document} (expected {policy.ai_document_sha256}, got {actual})"
        )
    if policy.header_version == 5 and policy.triage is not None and policy.triage.document:
        triage = policy.root / policy.triage.document
        if not triage.is_file():
            return f"configured fast triage document is missing: {policy.triage.document}"
    return None


def verify_repo_invariants(policy: Policy) -> list[InvariantFailure]:
    """Verify CRLF-normalized legal-file digests and optional compliance breadcrumbs."""
    failures: list[InvariantFailure] = []

    notice_path = policy.root / policy.ai_document
    if not notice_path.is_file():
        failures.append(
            InvariantFailure(
                InvariantKind.AI_NOTICE,
                policy.ai_document,
                f"required AI Coding Agent Notice is missing: {policy.ai_document}",
            )
        )
    else:
        actual = _normalized_sha256(notice_path)
        if actual != policy.ai_document_sha256:
            failures.append(
                InvariantFailure(
                    InvariantKind.AI_NOTICE,
                    policy.ai_document,
                    "required AI Coding Agent Notice does not match canonical digest "
                    + f"(expected {policy.ai_document_sha256}, got {actual})",
                )
            )

    if policy.license_sha256:
        license_path = policy.root / "LICENSE"
        if not license_path.is_file():
            failures.append(
                InvariantFailure(
                    InvariantKind.LICENSE_DIGEST,
                    "LICENSE",
                    "required LICENSE file is missing",
                )
            )
        else:
            actual_license = _normalized_sha256(license_path)
            if actual_license != policy.license_sha256:
                failures.append(
                    InvariantFailure(
                        InvariantKind.LICENSE_DIGEST,
                        "LICENSE",
                        "LICENSE does not match canonical edition digest "
                        + f"(expected {policy.license_sha256}, got {actual_license})",
                    )
                )

    if policy.triage is not None and policy.triage.document:
        triage_path = policy.root / policy.triage.document
        if not triage_path.is_file():
            if policy.header_version == 5:
                failures.append(
                    InvariantFailure(
                        InvariantKind.FAST_TRIAGE_DIGEST,
                        policy.triage.document,
                        f"configured fast triage document is missing: {policy.triage.document}",
                    )
                )
        elif policy.fast_triage_sha256:
            actual_triage = _normalized_sha256(triage_path)
            if actual_triage != policy.fast_triage_sha256:
                failures.append(
                    InvariantFailure(
                        InvariantKind.FAST_TRIAGE_DIGEST,
                        policy.triage.document,
                        f"{policy.triage.document} does not match canonical edition digest "
                        + f"(expected {policy.fast_triage_sha256}, got {actual_triage})",
                    )
                )

    for crumb in check_breadcrumbs(policy.root):
        if not crumb.ok:
            rel_crumb = crumb.path.relative_to(policy.root).as_posix()
            failures.append(
                InvariantFailure(
                    InvariantKind.BREADCRUMB,
                    rel_crumb,
                    "; ".join(crumb.errors),
                )
            )

    return failures


def print_findings(
    findings: Sequence[Finding],
    *,
    fmt: OutputFormat = OutputFormat.TEXT,
    invariants: Sequence[InvariantFailure] = (),
) -> None:
    """Render scan summary in human-readable text or deterministic JSON."""
    summary = ScanSummary.from_findings(findings, invariants=invariants)
    if fmt is OutputFormat.JSON:
        print(json.dumps(summary.to_json_payload(), indent=2, sort_keys=True))
        return
    for item in summary.invariants:
        print(f"invariant({item.kind.value}): {item.path} ({item.message})")
    for finding in summary.violations:
        suffix = f" ({finding.detail})" if finding.detail else ""
        print(f"{finding.state.value}: {finding.relative}{suffix}")
    print(" ".join(f"{state.value}={summary.counts[state]}" for state in State))
