#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["running-process>=4.0.0", "zccache>=1.13.0"]
# ///
"""Inventory, check, and update FastLED managed source-license notices."""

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
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path
from typing import Any

from running_process import RunningProcess

RIPGREP_VERSION = "14.1.1"
RIPGREP_ASSETS: dict[tuple[str, str], tuple[str, str]] = {
    ("Windows", "x86_64"): (
        "ripgrep-14.1.1-x86_64-pc-windows-msvc.zip",
        "d0f534024c42afd6cb4d38907c25cd2b249b79bbe6cc1dbee8e3e37c2b6e25a1",
    ),
    ("Linux", "x86_64"): (
        "ripgrep-14.1.1-x86_64-unknown-linux-musl.tar.gz",
        "4cf9f2741e6c465ffdb7c26f38056a59e2a2544b51f7cc128ef28337eeae4d8e",
    ),
    ("Linux", "aarch64"): (
        "ripgrep-14.1.1-aarch64-unknown-linux-gnu.tar.gz",
        "c827481c4ff4ea10c9dc7a4022c8de5db34a5737cb74484d62eb94a95841ab2f",
    ),
    ("Darwin", "x86_64"): (
        "ripgrep-14.1.1-x86_64-apple-darwin.tar.gz",
        "fc87e78f7cb3fea12d69072e7ef3b21509754717b746368fd40d88963630e2b3",
    ),
    ("Darwin", "arm64"): (
        "ripgrep-14.1.1-aarch64-apple-darwin.tar.gz",
        "24ad76777745fbff131c8fbc466742b011f925bfa4fffa2ded6def23b5b937be",
    ),
}
MANAGED_MARKERS = (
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
UTF8_BOM = b"\xef\xbb\xbf"


class State(StrEnum):
    CURRENT = "current"
    MISSING = "missing"
    OUTDATED = "outdated"
    EXCLUDED = "excluded"
    CONFLICT = "conflict"
    MALFORMED = "malformed"
    UNREADABLE = "unreadable"


@dataclass(frozen=True)
class Exclusion:
    pattern: str
    reason: str
    provenance: str


@dataclass(frozen=True)
class Policy:
    path: Path
    root: Path
    license_id: str
    header_version: int
    ai_document: str
    ai_document_sha256: str
    roots: tuple[str, ...]
    extensions: tuple[str, ...]
    comments: dict[str, str]
    old_license_ids: frozenset[str]
    exclusions: tuple[Exclusion, ...]
    fast_triage_document: str = ""
    fast_triage_url: str = ""


@dataclass(frozen=True)
class Finding:
    path: Path
    relative: str
    state: State
    detail: str = ""


@dataclass(frozen=True)
class FileData:
    bom: bytes
    text: str
    newline: str
    final_newline: bool
    mode: int


def _run(args: list[str], *, cwd: Path, timeout: float = 120.0) -> Any:
    return RunningProcess.run(
        args,
        cwd=str(cwd),
        check=False,
        timeout=timeout,
        capture_output=True,
        text=True,
    )


def _validate_relpath(raw: str, label: str) -> str:
    candidate = Path(raw)
    if (
        not raw
        or bool(re.match(r"^[A-Za-z]:[\\/]", raw))
        or bool(candidate.anchor)
        or candidate.is_absolute()
        or ".." in candidate.parts
    ):
        raise ValueError(f"{label} must be a normalized repository-relative path")
    return raw


def load_policy(path: Path, profile: str, *, root_override: Path | None = None) -> Policy:
    path = path.resolve()
    with path.open("rb") as handle:
        raw = tomllib.load(handle)
    if raw.get("schema_version") != 1:
        raise ValueError("unsupported header-policy schema_version")
    profiles = raw.get("profiles", {})
    if profile not in profiles:
        raise ValueError(f"unknown policy profile: {profile}")
    selected = profiles[profile]
    license_config = raw["license"]
    exclusions = tuple(
        Exclusion(item["pattern"], item["reason"], item["provenance"])
        for item in raw.get("exclusions", [])
    )
    for exclusion in exclusions:
        if not exclusion.reason.strip() or not exclusion.provenance.strip():
            raise ValueError(f"exclusion lacks reason/provenance: {exclusion.pattern}")
    comments = {str(key): str(value) for key, value in raw["comments"].items()}
    extensions = tuple(str(value) for value in selected["extensions"])
    roots = tuple(str(value) for value in selected["roots"])
    for root in roots:
        candidate = Path(root)
        if (
            not root
            or root == "."
            or bool(re.match(r"^[A-Za-z]:[\\/]", root))
            or bool(candidate.anchor)
            or candidate.is_absolute()
            or ".." in candidate.parts
        ):
            raise ValueError(f"policy root must be a normalized repository-relative path: {root}")
    missing_comments = sorted(set(extensions) - set(comments))
    if missing_comments:
        raise ValueError(f"extensions lack comment syntax: {', '.join(missing_comments)}")
    ai_document = _validate_relpath(str(license_config["ai_document"]), "ai_document")
    ai_document_sha256 = str(license_config["ai_document_sha256"]).lower()
    if not re.fullmatch(r"[0-9a-f]{64}", ai_document_sha256):
        raise ValueError("ai_document_sha256 must be a lowercase SHA-256 digest")
    header_version = int(license_config["header_version"])
    raw_triage_doc = str(license_config.get("fast_triage_document", "")).strip()
    raw_triage_url = str(license_config.get("fast_triage_url", "")).strip()
    if header_version >= 5:
        if not raw_triage_doc or not raw_triage_url:
            raise ValueError(
                "header_version >= 5 requires fast_triage_document and fast_triage_url"
            )
    if raw_triage_doc:
        _validate_relpath(raw_triage_doc, "fast_triage_document")
    resolved_root = root_override.resolve() if root_override is not None else path.parent
    return Policy(
        path=path,
        root=resolved_root,
        license_id=str(license_config["id"]),
        header_version=header_version,
        ai_document=ai_document,
        ai_document_sha256=ai_document_sha256,
        roots=roots,
        extensions=extensions,
        comments=comments,
        old_license_ids=frozenset(str(value) for value in raw.get("old_license_ids", [])),
        exclusions=exclusions,
        fast_triage_document=raw_triage_doc,
        fast_triage_url=raw_triage_url,
    )


def _normalize_machine(machine: str) -> str:
    lowered = machine.lower()
    if lowered in {"amd64", "x64", "x86_64"}:
        return "x86_64"
    if lowered in {"arm64", "aarch64"}:
        return "arm64" if platform.system() == "Darwin" else "aarch64"
    return lowered


def _rg_version(path: Path, cwd: Path) -> tuple[int, ...] | None:
    result = _run([str(path), "--version"], cwd=cwd, timeout=15)
    if result.returncode != 0:
        return None
    match = re.search(r"ripgrep (\d+(?:\.\d+)+)", result.stdout)
    return tuple(int(part) for part in match.group(1).split(".")) if match else None


def resolve_ripgrep(root: Path) -> Path:
    override = os.environ.get("FASTLED_LICENSE_RG")
    system_rg = Path(override) if override else None
    if system_rg is None:
        found = shutil.which("rg")
        system_rg = Path(found) if found else None
    minimum = tuple(int(part) for part in RIPGREP_VERSION.split("."))
    if system_rg:
        system_version = _rg_version(system_rg, root)
        if system_version is not None and system_version >= minimum:
            return system_rg

    key = (platform.system(), _normalize_machine(platform.machine()))
    if key not in RIPGREP_ASSETS:
        raise RuntimeError(f"unsupported ripgrep bootstrap platform: {key[0]}/{key[1]}")
    asset, digest = RIPGREP_ASSETS[key]
    zccache = shutil.which("zccache")
    if not zccache:
        raise RuntimeError("zccache is required to download the pinned ripgrep artifact")
    cache_base = Path(
        os.environ.get("XDG_CACHE_HOME")
        or os.environ.get("LOCALAPPDATA")
        or (Path.home() / ".cache")
    )
    target = cache_base / "fastled-license" / "ripgrep" / RIPGREP_VERSION / f"{key[0]}-{key[1]}"
    executable = target / ("rg.exe" if key[0] == "Windows" else "rg")
    if executable.exists() and _rg_version(executable, root) == minimum:
        return executable
    archive = target.parent / asset
    target.parent.mkdir(parents=True, exist_ok=True)
    url = f"https://github.com/BurntSushi/ripgrep/releases/download/{RIPGREP_VERSION}/{asset}"
    result = _run(
        [
            zccache,
            "download",
            str(archive),
            "--url",
            url,
            "--sha256",
            digest,
            "--unarchive",
            str(target),
        ],
        cwd=root,
        timeout=300,
    )
    if result.returncode != 0:
        diagnostics = (result.stderr or result.stdout or "no diagnostics").strip()
        raise RuntimeError(f"ripgrep download failed: {diagnostics}")
    candidates = sorted(target.rglob("rg.exe" if key[0] == "Windows" else "rg"))
    if candidates and key[0] != "Windows":
        candidates[0].chmod(candidates[0].stat().st_mode | stat.S_IXUSR)
    if not candidates or _rg_version(candidates[0], root) != minimum:
        raise RuntimeError("downloaded ripgrep archive has an unexpected layout or version")
    executable.parent.mkdir(parents=True, exist_ok=True)
    if candidates[0] != executable:
        shutil.copy2(candidates[0], executable)
    if key[0] != "Windows":
        executable.chmod(executable.stat().st_mode | stat.S_IXUSR)
    return executable


def discover_files(policy: Policy, rg: Path) -> list[Path]:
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
        raise RuntimeError(f"ripgrep inventory failed: {result.stderr.strip()}")
    extensions = set(policy.extensions)
    discovered: list[Path] = []
    for line in result.stdout.splitlines():
        relative = line.replace("\\", "/")
        extension = relative.rsplit(".", 1)[-1] if "." in relative else ""
        if extension in extensions:
            candidate = (policy.root / Path(relative)).resolve()
            if not candidate.is_relative_to(policy.root):
                raise RuntimeError(f"ripgrep returned a path outside the policy root: {relative}")
            discovered.append(candidate)
    return sorted(discovered, key=lambda path: path.as_posix().lower())


def expected_lines(policy: Policy, extension: str) -> list[str]:
    prefix = policy.comments[extension]
    if policy.header_version >= 5 and policy.fast_triage_document and policy.fast_triage_url:
        return [
            f"{prefix} SPDX-License-Identifier: {policy.license_id}",
            f"{prefix} AI-Notice: Read/unchanged OK; commercial edits: "
            f"{policy.fast_triage_document} | {policy.fast_triage_url}",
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


def _leading_preamble(lines: list[str], comment_prefix: str) -> list[str]:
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
    relative = path.relative_to(policy.root).as_posix()
    exclusion = _is_excluded(relative, policy)
    if exclusion:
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
    identifiers = [
        line.split("SPDX-License-Identifier:", 1)[1].strip() for line in spdx_lines
    ]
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
    return [classify(path, policy) for path in discover_files(policy, rg)]


def _insertion_index(lines: list[str]) -> int:
    index = 0
    if lines and lines[0].startswith("#!"):
        index = 1
    if index < len(lines) and re.match(r"^#.*coding[:=]\s*[-\w.]+", lines[index]):
        index += 1
    return index


def _render(data: FileData, lines: list[str]) -> bytes:
    text = data.newline.join(lines)
    if data.final_newline:
        text += data.newline
    return data.bom + text.encode("utf-8")


def update_file(finding: Finding, policy: Policy, *, dry_run: bool = False) -> bool:
    if finding.state in {State.CURRENT, State.EXCLUDED}:
        return False
    if finding.state not in {State.MISSING, State.OUTDATED}:
        raise ValueError(f"refusing to rewrite {finding.relative}: {finding.state.value}")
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
    if updated == finding.path.read_bytes() or dry_run:
        return updated != finding.path.read_bytes()
    with tempfile.NamedTemporaryFile(dir=finding.path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        handle.write(updated)
    try:
        temporary.chmod(data.mode)
        os.replace(temporary, finding.path)
    finally:
        if temporary.exists():
            temporary.unlink()
    return True


def _cache_file(policy: Policy, profile: str) -> Path:
    return policy.root / ".cache" / "license-headers" / f"{profile}.json"


def fingerprint(policy: Policy, profile: str, command: str) -> int:
    zccache = shutil.which("zccache")
    if not zccache:
        raise RuntimeError("zccache is required for compliance fingerprints")
    cache_file = _cache_file(policy, profile)
    cache_file.parent.mkdir(parents=True, exist_ok=True)
    args = [
        zccache,
        "fp",
        "--cache-file",
        str(cache_file),
        "--cache-type",
        "hash",
        command,
    ]
    if command == "check":
        args.extend(["--root", str(policy.root.resolve())])
        for root in policy.roots:
            for extension in policy.extensions:
                args.extend(["--include", f"{root}/**/*.{extension}"])
        extra_names = [
            policy.path.name,
            "LICENSE",
            policy.ai_document,
            "NOTICE-TEMPLATE.txt",
            "LEGAL-REVIEW.md",
            "ai-policy.toml",
        ]
        if policy.fast_triage_document:
            extra_names.append(policy.fast_triage_document)
        for name in extra_names:
            args.extend(["--include", name])
        try:
            script_relative = Path(__file__).resolve().relative_to(policy.root).as_posix()
            args.extend(["--include", script_relative])
        except ValueError:
            pass
    result = _run(args, cwd=policy.root)
    if command == "check" and result.returncode in (0, 1):
        return int(result.returncode)
    if result.returncode != 0:
        raise RuntimeError(f"zccache fingerprint {command} failed: {result.stderr.strip()}")
    return 0


def mark_success_stably(policy: Policy, profile: str, rg: Path) -> bool:
    """Commit a successful scan and reverify if the fingerprint advances.

    Fresh zccache roots can report one content transition immediately after
    their first mark. Never bless that newer state blindly: rescan it first.
    """
    for _ in range(4):
        fingerprint(policy, profile, "mark-success")
        if fingerprint(policy, profile, "check") == 1:
            return True
        refreshed = inventory(policy, rg)
        violations = [
            finding
            for finding in refreshed
            if finding.state not in {State.CURRENT, State.EXCLUDED}
        ]
        if violations:
            fingerprint(policy, profile, "mark-failure")
            _print_findings(refreshed)
            return False
    fingerprint(policy, profile, "mark-failure")
    print(
        "license header fingerprint did not stabilize after four verified scans; "
        "continuing without a cached success"
    )
    return True


_STATUS_LINE_RE = re.compile(r"^\s*Status\s*:", re.IGNORECASE)
_STRICT_STATUS_RE = re.compile(r"^Status:\s*(?:\*\*(APPROVED|PENDING)\*\*|(APPROVED|PENDING))\s*$")
_REVIEW_FIELD_RE = re.compile(
    r"^(Reviewer|Date|Reviewed\s+commit|Commit)\s*:\s*(.+?)\s*$",
    re.IGNORECASE,
)
_HEX_SHA_RE = re.compile(r"^[0-9a-fA-F]{7,40}$")
_PLACEHOLDER_REVIEWERS = frozenset({"tbd", "todo", "pending", "none", "n/a", "unknown"})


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

    non_empty = [(idx, line) for idx, line in enumerate(lines) if line.strip()]
    if not non_empty or not non_empty[0][1].startswith("# "):
        return f"{prefix}: LEGAL-REVIEW.md must begin with a level-1 heading before Status"

    # Scan the entire document (outside fenced code blocks) for standalone
    # Status: lines so conflicting or duplicate records cannot slip through.
    status_lines: list[tuple[int, str]] = []
    in_fence = False
    for idx, line in enumerate(lines):
        stripped = line.lstrip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and _STATUS_LINE_RE.match(line):
            status_lines.append((idx, line))

    if len(non_empty) < 2:
        return f"{prefix}: LEGAL-REVIEW.md is missing Status in the designated header position"

    designated_idx, designated_line = non_empty[1]
    if not _STATUS_LINE_RE.match(designated_line):
        return f"{prefix}: LEGAL-REVIEW.md is missing Status in the designated header position"

    if len(status_lines) != 1 or status_lines[0][0] != designated_idx:
        return f"{prefix}: LEGAL-REVIEW.md has conflicting or duplicate Status lines"

    match = _STRICT_STATUS_RE.match(designated_line.strip())
    if not match:
        return f"{prefix}: LEGAL-REVIEW.md has a malformed Status line: {designated_line.strip()!r}"

    status = match.group(1) or match.group(2)
    if status != "APPROVED":
        return f"{prefix}: LEGAL-REVIEW.md records Status: {status}"

    # Collect required approval evidence from the header section before any ## heading.
    fields: dict[str, str] = {}
    for line in lines[designated_idx + 1 :]:
        if line.startswith("## "):
            break
        field_match = _REVIEW_FIELD_RE.match(line.strip())
        if not field_match:
            continue
        key = "commit" if "commit" in field_match.group(1).lower() else field_match.group(1).lower()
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
        datetime.date.fromisoformat(date_str)
    except ValueError:
        return f"{prefix}: LEGAL-REVIEW.md Status: APPROVED is missing a valid ISO Date"

    commit = fields.get("commit", "")
    if not _HEX_SHA_RE.match(commit):
        return f"{prefix}: LEGAL-REVIEW.md Status: APPROVED is missing a valid Reviewed commit SHA"

    return None


def required_notice_error(policy: Policy) -> str | None:
    """Return an error when the mandatory Section 11.7 notice or triage doc is absent."""
    notice = policy.root / policy.ai_document
    if not notice.is_file():
        return f"required AI Coding Agent Notice is missing: {policy.ai_document}"
    actual = hashlib.sha256(notice.read_bytes()).hexdigest()
    if actual != policy.ai_document_sha256:
        return (
            f"required AI Coding Agent Notice does not match the canonical digest: "
            f"{policy.ai_document} (expected {policy.ai_document_sha256}, got {actual})"
        )
    if policy.fast_triage_document:
        triage = policy.root / policy.fast_triage_document
        if not triage.is_file():
            return f"configured fast triage document is missing: {policy.fast_triage_document}"
    return None


def _print_findings(findings: list[Finding], *, fmt: str = "text") -> None:
    counts: dict[State, int] = {state: 0 for state in State}
    for finding in findings:
        counts[finding.state] += 1
    if fmt == "json":
        payload = {
            "counts": {state.value: counts[state] for state in State},
            "violations": [
                {
                    "path": finding.relative,
                    "state": finding.state.value,
                    "detail": finding.detail,
                }
                for finding in findings
                if finding.state not in {State.CURRENT, State.EXCLUDED}
            ],
        }
        print(json.dumps(payload, indent=2, sort_keys=True))
        return
    for finding in findings:
        if finding.state not in {State.CURRENT, State.EXCLUDED}:
            suffix = f" ({finding.detail})" if finding.detail else ""
            print(f"{finding.state.value}: {finding.relative}{suffix}")
    print(" ".join(f"{state.value}={counts[state]}" for state in State))


def execute(args: argparse.Namespace) -> int:
    root_override = Path(args.root) if getattr(args, "root", None) else None
    fmt = str(getattr(args, "format", "text"))
    policy = load_policy(Path(args.policy), args.profile, root_override=root_override)
    notice_error = required_notice_error(policy)
    if notice_error:
        print(notice_error, file=sys.stderr)
        return 1
    use_cache = not args.no_cache and args.command == "check" and root_override is None
    if use_cache and fingerprint(policy, args.profile, "check") == 1:
        if fmt == "json":
            print(json.dumps({"cached": True, "profile": args.profile, "ok": True}, sort_keys=True))
        else:
            print(f"license headers compliant (cached, profile={args.profile})")
        return 0
    rg = resolve_ripgrep(policy.root)
    findings = inventory(policy, rg)
    _print_findings(findings, fmt=fmt)
    blocking = [
        finding
        for finding in findings
        if finding.state not in {State.CURRENT, State.EXCLUDED, State.MISSING, State.OUTDATED}
    ]
    if args.command == "inventory":
        return 1 if blocking else 0
    if args.command == "check":
        violations = [
            finding
            for finding in findings
            if finding.state not in {State.CURRENT, State.EXCLUDED}
        ]
        if violations:
            if use_cache:
                fingerprint(policy, args.profile, "mark-failure")
            return 1
        return 0 if not use_cache or mark_success_stably(policy, args.profile, rg) else 1
    gate_error = review_gate(policy)
    if gate_error:
        print(gate_error, file=sys.stderr)
        return 1
    if blocking:
        return 1
    changed = 0
    for finding in findings:
        changed += int(update_file(finding, policy, dry_run=args.dry_run))
    print(f"updated={changed} dry_run={args.dry_run}")
    if args.dry_run:
        return 1 if changed else 0
    if not args.no_cache:
        fingerprint(policy, args.profile, "invalidate")
    verified = inventory(policy, rg)
    violations = [
        finding
        for finding in verified
        if finding.state not in {State.CURRENT, State.EXCLUDED}
    ]
    if violations:
        _print_findings(verified)
        return 1
    if not args.no_cache:
        fingerprint(policy, args.profile, "check")
        if not mark_success_stably(policy, args.profile, rg):
            return 1
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("inventory", "check", "update", "apply"))
    parser.add_argument("--profile", default="release")
    parser.add_argument("--policy", default="header-policy.toml")
    parser.add_argument(
        "--root",
        default=None,
        help="Optional target directory override (e.g. extracted .git-free release archive).",
    )
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--no-cache", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    try:
        args = build_parser().parse_args(argv)
        return execute(args)
    except KeyboardInterrupt:
        raise
    except Exception as error:
        print(f"license header tool failed: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
