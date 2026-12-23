#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["jsonschema>=4.23.0"]
# ///
"""Verify exemplar provenance digests, JSON Schemas, repo hygiene, and C++ compilation."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
import tomllib
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass
from datetime import date
from enum import StrEnum
from pathlib import Path
from typing import Final, Protocol, TypeAlias, cast

from jsonschema import Draft202012Validator

JsonValue: TypeAlias = (
    str | int | float | bool | Mapping[str, "JsonValue"] | Sequence["JsonValue"] | None
)


class _ValidationErrorLike(Protocol):
    @property
    def path(self) -> Sequence[str | int]: ...

    @property
    def message(self) -> str: ...


class _SchemaValidatorLike(Protocol):
    def iter_errors(self, instance: JsonValue) -> Iterator[_ValidationErrorLike]: ...


ROOT: Final[Path] = Path(__file__).resolve().parent.parent
MIT_REQUIRED_PHRASE: Final[str] = (
    "The above copyright notice and this permission notice shall be included in"
)
FORBIDDEN_SECRET_RE: Final[re.Pattern[str]] = re.compile(
    r"BEGIN\s+(?:RSA\s+|EC\s+|OPENSSH\s+)?PRIVATE\s+KEY|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}",
    re.IGNORECASE,
)
SHELL_BASH_RE: Final[re.Pattern[str]] = re.compile(r"^\s*shell\s*:\s*bash\b", re.IGNORECASE)
CPP_COMPILERS: Final[Sequence[str]] = ("c++", "clang++", "g++")


class CheckName(StrEnum):
    """Distinct exemplar verification stages."""

    PROVENANCE = "provenance"
    HEADER_POLICY_SCHEMA = "header-policy-schema"
    BREADCRUMB_SCHEMA = "breadcrumb-schema"
    REPO_HYGIENE = "repo-hygiene"
    CPP_BUILD = "cpp-build"


class OutputFormat(StrEnum):
    """Supported CLI output encodings."""

    TEXT = "text"
    JSON = "json"


@dataclass(frozen=True)
class ProvenanceEntry:
    """Single SHA-256 digest line from PROVENANCE.sha256."""

    sha256: str
    relative_path: str


@dataclass(frozen=True)
class CheckOutcome:
    """Structured result of one exemplar verification check."""

    name: CheckName
    ok: bool
    detail: str


@dataclass(frozen=True)
class VerifyOptions:
    """Strongly typed CLI arguments for verify_exemplar."""

    root: Path
    run_cpp: bool
    fmt: OutputFormat


def _to_json_value(value: object, *, label: str) -> JsonValue:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, list):
        raw_list = cast(list[object], value)
        return [_to_json_value(elem, label=f"{label}[{idx}]") for idx, elem in enumerate(raw_list)]
    if isinstance(value, dict):
        raw_dict = cast(dict[object, object], value)
        result: dict[str, JsonValue] = {}
        for key, item in raw_dict.items():
            if not isinstance(key, str):
                msg = f"{label}: non-string mapping key"
                raise ValueError(msg)
            result[key] = _to_json_value(item, label=f"{label}.{key}")
        return result
    msg = f"{label}: unsupported TOML/JSON value type {type(value).__name__}"
    raise ValueError(msg)


def _load_toml_table(path: Path) -> Mapping[str, JsonValue]:
    with path.open("rb") as handle:
        raw = cast(Mapping[str, object], tomllib.load(handle))
    return {key: _to_json_value(val, label=f"{path.name}.{key}") for key, val in raw.items()}


def _load_json_table(path: Path) -> Mapping[str, JsonValue]:
    decoded = cast(object, json.loads(path.read_text(encoding="utf-8")))
    converted = _to_json_value(decoded, label=path.name)
    if not isinstance(converted, dict):
        msg = f"{path}: JSON schema root must be an object"
        raise ValueError(msg)
    return converted


def parse_provenance_manifest(manifest_path: Path) -> list[ProvenanceEntry]:
    """Parse PROVENANCE.sha256 into typed ProvenanceEntry records."""
    entries: list[ProvenanceEntry] = []
    for line_no, raw_line in enumerate(
        manifest_path.read_text(encoding="utf-8").splitlines(),
        start=1,
    ):
        line = raw_line.strip()
        if not line:
            continue
        if "  " not in line:
            msg = f"{manifest_path}:{line_no}: malformed SHA-256 manifest line"
            raise ValueError(msg)
        digest, relative_path = line.split("  ", 1)
        if not re.fullmatch(r"[0-9a-f]{64}", digest):
            msg = f"{manifest_path}:{line_no}: invalid SHA-256 digest {digest!r}"
            raise ValueError(msg)
        entries.append(ProvenanceEntry(sha256=digest, relative_path=relative_path))
    if not entries:
        msg = f"{manifest_path}: manifest contains no entries"
        raise ValueError(msg)
    return entries


def verify_provenance(root: Path) -> CheckOutcome:
    """Verify every vendored file matches its pinned SHA-256 digest."""
    manifest = root / "PROVENANCE.sha256"
    if not manifest.is_file():
        return CheckOutcome(CheckName.PROVENANCE, False, "PROVENANCE.sha256 is missing")
    entries = parse_provenance_manifest(manifest)
    mismatches: list[str] = []
    for entry in entries:
        target = root / entry.relative_path
        if not target.is_file():
            mismatches.append(f"missing {entry.relative_path}")
            continue
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        if actual != entry.sha256:
            mismatches.append(
                f"digest mismatch for {entry.relative_path}: expected {entry.sha256}, got {actual}"
            )
    if mismatches:
        return CheckOutcome(CheckName.PROVENANCE, False, "; ".join(mismatches))
    return CheckOutcome(
        CheckName.PROVENANCE,
        True,
        f"{len(entries)} vendored files match PROVENANCE.sha256",
    )


def verify_toml_against_schema(
    toml_path: Path,
    schema_path: Path,
    *,
    name: CheckName,
) -> CheckOutcome:
    """Validate a TOML document against a Draft 2020-12 JSON Schema."""
    if not toml_path.is_file():
        return CheckOutcome(name, False, f"missing document: {toml_path.name}")
    if not schema_path.is_file():
        return CheckOutcome(name, False, f"missing schema: {schema_path.name}")
    document = _load_toml_table(toml_path)
    schema = _load_json_table(schema_path)
    validator = cast(_SchemaValidatorLike, Draft202012Validator(dict(schema)))
    schema_errors = sorted(
        validator.iter_errors(dict(document)),
        key=lambda err: [str(part) for part in err.path],
    )
    if schema_errors:
        formatted = "; ".join(
            f"{'.'.join(str(part) for part in err.path) or '<root>'}: {err.message}"
            for err in schema_errors
        )
        return CheckOutcome(name, False, formatted)
    return CheckOutcome(name, True, f"{toml_path.name} conforms to {schema_path.name}")


def verify_breadcrumb_policy(root: Path) -> CheckOutcome:
    """Validate .compliance/blink-engine.toml against its schema and temporal/secret rules."""
    breadcrumb_path = root / ".compliance" / "blink-engine.toml"
    schema_outcome = verify_toml_against_schema(
        breadcrumb_path,
        root / "compliance-breadcrumb.schema.json",
        name=CheckName.BREADCRUMB_SCHEMA,
    )
    if not schema_outcome.ok:
        return schema_outcome
    raw_text = breadcrumb_path.read_text(encoding="utf-8")
    if FORBIDDEN_SECRET_RE.search(raw_text):
        return CheckOutcome(
            CheckName.BREADCRUMB_SCHEMA,
            False,
            "embedded secret or private key detected in breadcrumb",
        )
    data = _load_toml_table(breadcrumb_path)
    disclosed = data.get("disclosed_date")
    monetized = data.get("monetization_date")
    if (
        isinstance(disclosed, str)
        and isinstance(monetized, str)
        and date.fromisoformat(disclosed) > date.fromisoformat(monetized)
    ):
        return CheckOutcome(
            CheckName.BREADCRUMB_SCHEMA,
            False,
            f"disclosed_date ({disclosed}) is after monetization_date ({monetized})",
        )
    return CheckOutcome(
        CheckName.BREADCRUMB_SCHEMA,
        True,
        ".compliance/blink-engine.toml passes JSON Schema and policy checks",
    )


def verify_repo_hygiene(root: Path) -> CheckOutcome:
    """Ensure zero bash scripts, zero symlinks, and complete third-party MIT notice."""
    issues: list[str] = []
    ignored_dirs = {".git", ".venv", ".cache", ".pytest_cache", ".ruff_cache", "__pycache__"}
    for candidate in sorted(root.rglob("*")):
        if any(part in ignored_dirs for part in candidate.relative_to(root).parts):
            continue
        if candidate.is_symlink():
            issues.append(f"symlink not allowed: {candidate.relative_to(root).as_posix()}")
        if candidate.suffix == ".sh":
            issues.append(f"shell script not allowed: {candidate.relative_to(root).as_posix()}")

    workflows_dir = root / ".github" / "workflows"
    if workflows_dir.is_dir():
        for workflow in sorted(workflows_dir.glob("*.yml")):
            for line_no, line in enumerate(
                workflow.read_text(encoding="utf-8").splitlines(),
                start=1,
            ):
                if SHELL_BASH_RE.match(line):
                    issues.append(f"{workflow.name}:{line_no}: bash shell is forbidden")

    gitattributes = root / ".gitattributes"
    if not gitattributes.is_file():
        issues.append("missing .gitattributes (required to preserve LF line endings for SHA-256)")
    elif "eol=lf" not in gitattributes.read_text(encoding="utf-8"):
        issues.append(".gitattributes must enforce eol=lf for cross-platform SHA-256 stability")

    third_party = root / "src" / "third_party" / "crc8.h"
    if not third_party.is_file():
        issues.append("missing src/third_party/crc8.h")
    else:
        content = third_party.read_text(encoding="utf-8")
        if MIT_REQUIRED_PHRASE not in content:
            issues.append("src/third_party/crc8.h is missing the complete MIT permission notice")

    if issues:
        return CheckOutcome(CheckName.REPO_HYGIENE, False, "; ".join(issues))
    return CheckOutcome(
        CheckName.REPO_HYGIENE,
        True,
        "zero .sh files, zero symlinks, zero bash workflow steps, MIT notice intact",
    )


def find_cpp_compiler() -> Path | None:
    """Locate an available C++ compiler on PATH."""
    for name in CPP_COMPILERS:
        found = shutil.which(name)
        if found is not None:
            return Path(found)
    return None


def verify_cpp_build(root: Path) -> CheckOutcome:
    """Compile and execute the C++ unit test and proprietary Larger Work example."""
    compiler = find_cpp_compiler()
    if compiler is None:
        return CheckOutcome(
            CheckName.CPP_BUILD,
            False,
            f"no C++ compiler found on PATH (tried: {', '.join(CPP_COMPILERS)})",
        )
    targets = (
        ("test_blink_engine", root / "tests" / "test_blink_engine.cpp"),
        ("proprietary_lamp", root / "examples" / "proprietary_lamp" / "main.cpp"),
    )
    lib_source = root / "src" / "blink_engine.cpp"
    include_dir = root / "src"
    with tempfile.TemporaryDirectory(prefix="blink_engine_cpp_") as tmp_dir:
        out_dir = Path(tmp_dir)
        for label, entry_cpp in targets:
            binary = out_dir / label
            compile_proc = subprocess.run(
                [
                    str(compiler),
                    "-std=c++17",
                    "-Wall",
                    "-Wextra",
                    "-Werror",
                    "-pedantic",
                    "-I",
                    str(include_dir),
                    str(lib_source),
                    str(entry_cpp),
                    "-o",
                    str(binary),
                ],
                cwd=root,
                capture_output=True,
                text=True,
                timeout=60,
                check=False,
            )
            if compile_proc.returncode != 0:
                detail = (compile_proc.stderr or compile_proc.stdout).strip()
                return CheckOutcome(CheckName.CPP_BUILD, False, f"{label} compile failed: {detail}")
            run_proc = subprocess.run(
                [str(binary)],
                cwd=root,
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
            if run_proc.returncode != 0:
                detail = (run_proc.stderr or run_proc.stdout).strip()
                return CheckOutcome(CheckName.CPP_BUILD, False, f"{label} run failed: {detail}")
    return CheckOutcome(
        CheckName.CPP_BUILD,
        True,
        f"compiled and ran unit test + proprietary example with {compiler.name}",
    )


def run_all_checks(options: VerifyOptions) -> list[CheckOutcome]:
    """Execute all configured exemplar checks."""
    outcomes = [
        verify_provenance(options.root),
        verify_toml_against_schema(
            options.root / "header-policy.toml",
            options.root / "header-policy.schema.json",
            name=CheckName.HEADER_POLICY_SCHEMA,
        ),
        verify_breadcrumb_policy(options.root),
        verify_repo_hygiene(options.root),
    ]
    if options.run_cpp:
        outcomes.append(verify_cpp_build(options.root))
    return outcomes


class _ParsedArgs(argparse.Namespace):
    def __init__(self) -> None:
        super().__init__()
        self.root: str = str(ROOT)
        self.cpp: bool = False
        self.format: str = OutputFormat.TEXT.value


def parse_options(argv: Sequence[str] | None = None) -> VerifyOptions:
    """Parse CLI arguments into a strongly typed VerifyOptions object."""
    parser = argparse.ArgumentParser(description=__doc__)
    _ = parser.add_argument("--root", default=str(ROOT), help="Exemplar repository root")
    _ = parser.add_argument(
        "--cpp",
        action="store_true",
        help="Also compile and run the C++17 unit test and proprietary Larger Work example",
    )
    _ = parser.add_argument(
        "--format",
        choices=tuple(item.value for item in OutputFormat),
        default=OutputFormat.TEXT.value,
    )
    parsed = parser.parse_args(
        list(argv) if argv is not None else None,
        namespace=_ParsedArgs(),
    )
    return VerifyOptions(
        root=Path(parsed.root).resolve(),
        run_cpp=parsed.cpp,
        fmt=OutputFormat(parsed.format),
    )


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entrypoint."""
    options = parse_options(argv)
    outcomes = run_all_checks(options)
    all_ok = all(item.ok for item in outcomes)
    if options.fmt is OutputFormat.JSON:
        payload: dict[str, object] = {
            "ok": all_ok,
            "checks": [
                {"name": item.name.value, "ok": item.ok, "detail": item.detail} for item in outcomes
            ],
        }
        print(json.dumps(payload, indent=2, sort_keys=True))
    else:
        for item in outcomes:
            status = "PASS" if item.ok else "FAIL"
            print(f"[{status}] {item.name.value}: {item.detail}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
