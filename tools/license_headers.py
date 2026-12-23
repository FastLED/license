#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["running-process>=4.0.0", "zccache>=1.13.0"]
# ///
"""Inventory, check, and update FastLED managed source-license notices."""

from __future__ import annotations

import argparse
import datetime
import fnmatch
import hashlib
import json
import os
import platform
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

RIPGREP_VERSION: Final[str] = "14.1.1"
UTF8_BOM: Final[bytes] = b"\xef\xbb\xbf"
MANAGED_MARKERS: Final[Sequence[str]] = (
    "SPDX-License-Identifier:",
    "AI-Notice:",
    "AI-Policy:",
    "not a license notice; removable per LICENSE Section 11.7",
    # Legacy header-version-1 marker lines, still recognized so previously
    # stamped notices classify as upgradable instead of foreign.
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


class Command(StrEnum):
    """Supported CLI subcommands."""

    INVENTORY = "inventory"
    CHECK = "check"
    UPDATE = "update"
    APPLY = "apply"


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


class PlatformOS(StrEnum):
    """Operating systems supported for pinned ripgrep downloads."""

    WINDOWS = "Windows"
    LINUX = "Linux"
    DARWIN = "Darwin"

    @classmethod
    def detect(cls) -> PlatformOS:
        raw = platform.system()
        try:
            return cls(raw)
        except ValueError as exc:
            msg = f"unsupported ripgrep bootstrap OS: {raw}"
            raise RuntimeError(msg) from exc

    @property
    def executable_name(self) -> str:
        return "rg.exe" if self is PlatformOS.WINDOWS else "rg"


class CpuArch(StrEnum):
    """CPU architectures supported for pinned ripgrep downloads."""

    X86_64 = "x86_64"
    AARCH64 = "aarch64"
    ARM64 = "arm64"

    @classmethod
    def detect(cls, os_kind: PlatformOS) -> CpuArch:
        lowered = platform.machine().lower()
        if lowered in {"amd64", "x64", "x86_64"}:
            return cls.X86_64
        if lowered in {"arm64", "aarch64"}:
            return cls.ARM64 if os_kind is PlatformOS.DARWIN else cls.AARCH64
        msg = f"unsupported ripgrep bootstrap architecture: {os_kind.value}/{lowered}"
        raise RuntimeError(msg)


@dataclass(frozen=True)
class PlatformTarget:
    """Host OS + CPU architecture pair used to select pinned binaries."""

    os: PlatformOS
    arch: CpuArch

    @classmethod
    def current(cls) -> PlatformTarget:
        os_kind = PlatformOS.detect()
        return cls(os=os_kind, arch=CpuArch.detect(os_kind))

    @property
    def slug(self) -> str:
        return f"{self.os.value}-{self.arch.value}"

    @property
    def executable_name(self) -> str:
        return self.os.executable_name


@dataclass(frozen=True)
class RipgrepAsset:
    """Pinned release archive filename and SHA-256 digest for ripgrep."""

    filename: str
    sha256: str


RIPGREP_ASSETS: Final[Mapping[PlatformTarget, RipgrepAsset]] = MappingProxyType(
    {
        PlatformTarget(PlatformOS.WINDOWS, CpuArch.X86_64): RipgrepAsset(
            filename="ripgrep-14.1.1-x86_64-pc-windows-msvc.zip",
            sha256="d0f534024c42afd6cb4d38907c25cd2b249b79bbe6cc1dbee8e3e37c2b6e25a1",
        ),
        PlatformTarget(PlatformOS.LINUX, CpuArch.X86_64): RipgrepAsset(
            filename="ripgrep-14.1.1-x86_64-unknown-linux-musl.tar.gz",
            sha256="4cf9f2741e6c465ffdb7c26f38056a59e2a2544b51f7cc128ef28337eeae4d8e",
        ),
        PlatformTarget(PlatformOS.LINUX, CpuArch.AARCH64): RipgrepAsset(
            filename="ripgrep-14.1.1-aarch64-unknown-linux-gnu.tar.gz",
            sha256="c827481c4ff4ea10c9dc7a4022c8de5db34a5737cb74484d62eb94a95841ab2f",
        ),
        PlatformTarget(PlatformOS.DARWIN, CpuArch.X86_64): RipgrepAsset(
            filename="ripgrep-14.1.1-x86_64-apple-darwin.tar.gz",
            sha256="fc87e78f7cb3fea12d69072e7ef3b21509754717b746368fd40d88963630e2b3",
        ),
        PlatformTarget(PlatformOS.DARWIN, CpuArch.ARM64): RipgrepAsset(
            filename="ripgrep-14.1.1-aarch64-apple-darwin.tar.gz",
            sha256="24ad76777745fbff131c8fbc466742b011f925bfa4fffa2ded6def23b5b937be",
        ),
    }
)


@dataclass(frozen=True, order=True)
class SemVer:
    """Three-component semantic version."""

    major: int
    minor: int
    patch: int

    @classmethod
    def parse(cls, raw: str) -> SemVer | None:
        match = re.search(r"(\d+)\.(\d+)\.(\d+)", raw)
        if not match:
            return None
        return cls(
            major=int(match.group(1)),
            minor=int(match.group(2)),
            patch=int(match.group(3)),
        )

    @classmethod
    def from_string(cls, raw: str) -> SemVer:
        parsed = cls.parse(raw)
        if parsed is None:
            msg = f"invalid semantic version: {raw!r}"
            raise ValueError(msg)
        return parsed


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
    """Validated header-policy.toml configuration for a single profile."""

    path: Path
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
    """Aggregated counts and violations across an inventory scan."""

    counts: Mapping[State, int]
    violations: Sequence[Finding]

    @classmethod
    def from_findings(cls, findings: Sequence[Finding]) -> ScanSummary:
        counts: dict[State, int] = dict.fromkeys(State, 0)
        violations: list[Finding] = []
        for finding in findings:
            counts[finding.state] += 1
            if not finding.state.is_compliant:
                violations.append(finding)
        return cls(counts=MappingProxyType(counts), violations=tuple(violations))

    def to_json_payload(self) -> dict[str, object]:
        return {
            "counts": {state.value: self.counts[state] for state in State},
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


@dataclass(frozen=True)
class CliOptions:
    """Strongly typed CLI arguments."""

    command: Command
    profile: str
    policy: Path
    root: Path | None
    fmt: OutputFormat
    dry_run: bool
    no_cache: bool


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
    table: dict[str, object] = {}
    for item_key, item_value in raw.items():  # pyright: ignore[reportUnknownVariableType]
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
    values: list[str] = []
    for element in raw:  # pyright: ignore[reportUnknownVariableType]
        if not isinstance(element, str):
            msg = f"policy field {key!r} must contain only strings"
            raise ValueError(msg)
        values.append(element)
    return values


def _parse_exclusions(parent: Mapping[str, object]) -> tuple[Exclusion, ...]:
    raw = parent.get("exclusions")
    if raw is None:
        return ()
    if not isinstance(raw, list):
        msg = "policy field 'exclusions' must be a list of tables"
        raise ValueError(msg)
    parsed: list[Exclusion] = []
    for entry in raw:  # pyright: ignore[reportUnknownVariableType]
        if not isinstance(entry, dict):
            msg = "each policy exclusion must be a table"
            raise ValueError(msg)
        table: dict[str, object] = {}
        for k, v in entry.items():  # pyright: ignore[reportUnknownVariableType]
            if not isinstance(k, str):
                msg = "exclusion keys must be strings"
                raise ValueError(msg)
            table[k] = v
        exclusion = Exclusion(
            pattern=_expect_str(table, "pattern"),
            reason=_expect_str(table, "reason"),
            provenance=_expect_str(table, "provenance"),
        )
        if not exclusion.reason.strip() or not exclusion.provenance.strip():
            msg = f"exclusion lacks reason/provenance: {exclusion.pattern}"
            raise ValueError(msg)
        parsed.append(exclusion)
    return tuple(parsed)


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
    """Load and validate header-policy.toml for the requested profile."""
    path = path.resolve()
    raw = _load_toml_table(path)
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

    extensions_list = _expect_str_list(selected, "extensions")
    extensions = frozenset(extensions_list)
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
    if header_version >= 5:
        if not raw_triage_doc or not raw_triage_url:
            msg = "header_version >= 5 requires fast_triage_document and fast_triage_url"
            raise ValueError(msg)
        validated_doc = _validate_relpath(raw_triage_doc, "fast_triage_document")
        triage = FastTriageConfig(document=validated_doc, url=raw_triage_url)
    elif raw_triage_doc or raw_triage_url:
        validated_doc = (
            _validate_relpath(raw_triage_doc, "fast_triage_document") if raw_triage_doc else ""
        )
        triage = FastTriageConfig(document=validated_doc, url=raw_triage_url)

    resolved_root = root_override.resolve() if root_override is not None else path.parent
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


def _rg_version(path: Path, cwd: Path) -> SemVer | None:
    result = _run([str(path), "--version"], cwd=cwd, timeout=15)
    if result.returncode != 0:
        return None
    match = re.search(r"ripgrep (\d+\.\d+\.\d+)", result.stdout)
    return SemVer.parse(match.group(1)) if match else None


def resolve_ripgrep(root: Path) -> Path:
    """Locate a compatible ripgrep binary or download the pinned release via zccache."""
    override = os.environ.get("FASTLED_LICENSE_RG")
    system_rg = Path(override) if override else None
    if system_rg is None:
        found = shutil.which("rg")
        system_rg = Path(found) if found else None
    minimum = SemVer.from_string(RIPGREP_VERSION)
    if system_rg is not None:
        system_version = _rg_version(system_rg, root)
        if system_version is not None and system_version >= minimum:
            return system_rg

    target_platform = PlatformTarget.current()
    asset = RIPGREP_ASSETS.get(target_platform)
    if asset is None:
        msg = f"unsupported ripgrep bootstrap platform: {target_platform.slug}"
        raise RuntimeError(msg)
    zccache = shutil.which("zccache")
    if not zccache:
        msg = "zccache is required to download the pinned ripgrep artifact"
        raise RuntimeError(msg)
    cache_base = Path(
        os.environ.get("XDG_CACHE_HOME")
        or os.environ.get("LOCALAPPDATA")
        or (Path.home() / ".cache")
    )
    target_dir = cache_base / "fastled-license" / "ripgrep" / RIPGREP_VERSION / target_platform.slug
    executable = target_dir / target_platform.executable_name
    if executable.exists() and _rg_version(executable, root) == minimum:
        return executable
    archive = target_dir.parent / asset.filename
    target_dir.parent.mkdir(parents=True, exist_ok=True)
    url = (
        f"https://github.com/BurntSushi/ripgrep/releases/download/{RIPGREP_VERSION}/{asset.filename}"
    )
    result = _run(
        [
            zccache,
            "download",
            str(archive),
            "--url",
            url,
            "--sha256",
            asset.sha256,
            "--unarchive",
            str(target_dir),
        ],
        cwd=root,
        timeout=300,
    )
    if result.returncode != 0:
        diagnostics = (result.stderr or result.stdout or "no diagnostics").strip()
        msg = f"ripgrep download failed: {diagnostics}"
        raise RuntimeError(msg)
    candidates = sorted(target_dir.rglob(target_platform.executable_name))
    if candidates and target_platform.os is not PlatformOS.WINDOWS:
        candidates[0].chmod(candidates[0].stat().st_mode | stat.S_IXUSR)
    if not candidates or _rg_version(candidates[0], root) != minimum:
        msg = "downloaded ripgrep archive has an unexpected layout or version"
        raise RuntimeError(msg)
    executable.parent.mkdir(parents=True, exist_ok=True)
    if candidates[0] != executable:
        _ = shutil.copy2(candidates[0], executable)
    if target_platform.os is not PlatformOS.WINDOWS:
        executable.chmod(executable.stat().st_mode | stat.S_IXUSR)
    return executable


def discover_files(policy: Policy, rg: Path) -> list[Path]:
    """Enumerate all tracked-extension files beneath configured roots using ripgrep."""
    existing_roots = [root for root in policy.roots if (policy.root / root).exists()]
    if not existing_roots:
        return []
    result = _run(
        [
            str(rg),
            "--files",
            "--hidden",
            "--no-ignore",
            "--no-messages",
            *existing_roots,
        ],
        cwd=policy.root,
    )
    if result.returncode not in (0, 1):
        msg = f"ripgrep inventory failed: {result.stderr.strip()}"
        raise RuntimeError(msg)
    discovered: list[Path] = []
    for line in result.stdout.splitlines():
        relative = line.replace("\\", "/")
        extension = relative.rsplit(".", 1)[-1] if "." in relative else ""
        if extension in policy.extensions:
            candidate = (policy.root / Path(relative)).resolve()
            if not candidate.is_relative_to(policy.root):
                msg = f"ripgrep returned a path outside the policy root: {relative}"
                raise RuntimeError(msg)
            discovered.append(candidate)
    return sorted(discovered, key=lambda item: item.as_posix().lower())


def expected_lines(policy: Policy, extension: str) -> list[str]:
    """Return the canonical managed header lines for a given file extension."""
    prefix = policy.comments[extension]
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
    """Return the complete leading comment/legal preamble."""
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


def inventory(policy: Policy, rg: Path) -> list[Finding]:
    """Scan and classify every policy-scoped file."""
    return [classify(path, policy) for path in discover_files(policy, rg)]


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
    return policy.root / ".cache" / "license-headers" / f"{profile}.json"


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
        extra_names = [
            policy.path.name,
            "LICENSE",
            policy.ai_document,
            "NOTICE-TEMPLATE.txt",
            "LEGAL-REVIEW.md",
            "ai-policy.toml",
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
        msg = f"zccache fingerprint {resolved_action.value} failed: {result.stderr.strip()}"
        raise RuntimeError(msg)
    return FingerprintResult.MISS_OR_OK


def mark_success_stably(policy: Policy, profile: str, rg: Path) -> bool:
    """Commit a successful scan and reverify if the fingerprint advances.

    Fresh zccache roots can report one content transition immediately after
    their first mark. Never bless that newer state blindly: rescan it first.
    """
    for _ in range(4):
        _ = fingerprint(policy, profile, FingerprintAction.MARK_SUCCESS)
        if fingerprint(policy, profile, FingerprintAction.CHECK) is FingerprintResult.CACHE_HIT:
            return True
        refreshed = inventory(policy, rg)
        summary = ScanSummary.from_findings(refreshed)
        if summary.violations:
            _ = fingerprint(policy, profile, FingerprintAction.MARK_FAILURE)
            _print_findings(refreshed)
            return False
    _ = fingerprint(policy, profile, FingerprintAction.MARK_FAILURE)
    print(
        "license header fingerprint did not stabilize after four verified scans; "
        + "continuing without a cached success"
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
    """Return an error when stamping this identifier is not yet allowed.

    A non-release-candidate identifier may be stamped only after the legal
    review recorded in LEGAL-REVIEW.md (next to the policy file) carries a
    single unambiguous Status: APPROVED line in the designated header
    position (immediately after the top-level heading) together with required
    approval evidence (Reviewer, Date, and Reviewed commit). A missing,
    pending, conflicting, malformed, or unverified record fails closed.
    Identifiers carrying an "-rc" suffix are always allowed; they are
    self-identifying as unreviewed.
    """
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
    actual = hashlib.sha256(notice.read_bytes()).hexdigest()
    if actual != policy.ai_document_sha256:
        return (
            "required AI Coding Agent Notice does not match the canonical digest: "
            + f"{policy.ai_document} (expected {policy.ai_document_sha256}, got {actual})"
        )
    if policy.triage is not None and policy.triage.document:
        triage = policy.root / policy.triage.document
        if not triage.is_file():
            return f"configured fast triage document is missing: {policy.triage.document}"
    return None


def _print_findings(
    findings: Sequence[Finding],
    *,
    fmt: OutputFormat = OutputFormat.TEXT,
) -> None:
    summary = ScanSummary.from_findings(findings)
    if fmt is OutputFormat.JSON:
        print(json.dumps(summary.to_json_payload(), indent=2, sort_keys=True))
        return
    for finding in summary.violations:
        suffix = f" ({finding.detail})" if finding.detail else ""
        print(f"{finding.state.value}: {finding.relative}{suffix}")
    print(" ".join(f"{state.value}={summary.counts[state]}" for state in State))


def _execute_update(
    options: CliOptions,
    policy: Policy,
    findings: Sequence[Finding],
    rg: Path,
) -> int:
    gate_error = review_gate(policy)
    if gate_error:
        print(gate_error, file=sys.stderr)
        return 1
    if any(finding.state.is_blocking for finding in findings):
        return 1
    changed = sum(
        int(update_file(finding, policy, dry_run=options.dry_run)) for finding in findings
    )
    print(f"updated={changed} dry_run={options.dry_run}")
    if options.dry_run:
        return 1 if changed else 0
    if not options.no_cache:
        _ = fingerprint(policy, options.profile, FingerprintAction.INVALIDATE)
    verified = inventory(policy, rg)
    if ScanSummary.from_findings(verified).violations:
        _print_findings(verified)
        return 1
    if not options.no_cache:
        _ = fingerprint(policy, options.profile, FingerprintAction.CHECK)
        if not mark_success_stably(policy, options.profile, rg):
            return 1
    return 0


def execute(options: CliOptions) -> int:
    """Run the requested CLI command using validated options."""
    policy = load_policy(options.policy, options.profile, root_override=options.root)
    notice_error = required_notice_error(policy)
    if notice_error:
        print(notice_error, file=sys.stderr)
        return 1
    use_cache = (
        not options.no_cache
        and options.command is Command.CHECK
        and options.root is None
    )
    if (
        use_cache
        and fingerprint(policy, options.profile, FingerprintAction.CHECK)
        is FingerprintResult.CACHE_HIT
    ):
        if options.fmt is OutputFormat.JSON:
            print(
                json.dumps(
                    {"cached": True, "profile": options.profile, "ok": True},
                    sort_keys=True,
                )
            )
        else:
            print(f"license headers compliant (cached, profile={options.profile})")
        return 0
    rg = resolve_ripgrep(policy.root)
    findings = inventory(policy, rg)
    _print_findings(findings, fmt=options.fmt)
    if options.command is Command.INVENTORY:
        return 1 if any(finding.state.is_blocking for finding in findings) else 0
    if options.command is Command.CHECK:
        if ScanSummary.from_findings(findings).violations:
            if use_cache:
                _ = fingerprint(policy, options.profile, FingerprintAction.MARK_FAILURE)
            return 1
        if not use_cache or mark_success_stably(policy, options.profile, rg):
            return 0
        return 1
    return _execute_update(options, policy, findings, rg)


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    _ = parser.add_argument("command", choices=tuple(item.value for item in Command))
    _ = parser.add_argument("--profile", default="release")
    _ = parser.add_argument("--policy", default="header-policy.toml")
    _ = parser.add_argument(
        "--root",
        default=None,
        help="Optional target directory override (e.g. extracted .git-free release archive).",
    )
    _ = parser.add_argument(
        "--format",
        choices=tuple(item.value for item in OutputFormat),
        default=OutputFormat.TEXT.value,
    )
    _ = parser.add_argument("--dry-run", action="store_true")
    _ = parser.add_argument("--no-cache", action="store_true")
    return parser


class _ParsedArgs(argparse.Namespace):
    def __init__(self) -> None:
        super().__init__()
        self.command: str = Command.CHECK.value
        self.profile: str = "release"
        self.policy: str = "header-policy.toml"
        self.root: str | None = None
        self.format: str = OutputFormat.TEXT.value
        self.dry_run: bool = False
        self.no_cache: bool = False


def parse_options(argv: Sequence[str] | None = None) -> CliOptions:
    """Parse CLI arguments into a strongly typed CliOptions object."""
    parsed = build_parser().parse_args(
        list(argv) if argv is not None else None,
        namespace=_ParsedArgs(),
    )
    return CliOptions(
        command=Command(parsed.command),
        profile=parsed.profile,
        policy=Path(parsed.policy),
        root=Path(parsed.root) if parsed.root is not None else None,
        fmt=OutputFormat(parsed.format),
        dry_run=parsed.dry_run,
        no_cache=parsed.no_cache,
    )


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entrypoint."""
    try:
        return execute(parse_options(argv))
    except KeyboardInterrupt:
        raise
    except (OSError, RuntimeError, ValueError, tomllib.TOMLDecodeError) as error:
        print(f"license header tool failed: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
