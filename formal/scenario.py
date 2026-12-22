#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Compile and check a Lean 4 scenario file against the license contract (zero bash)."""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORMAL = ROOT / "formal"
LEAN_VERSION = "4.29.1"

CONTRACT_MODULES: tuple[str, ...] = (
    "Domain",
    "Notice",
    "Reciprocity",
    "History",
    "Grants",
    "Distribution",
    "Remedies",
)

FORBIDDEN_TOKENS_RE = re.compile(r"\b(sorry|admit|axiom|native_decide)\b")


def strip_lean_comments(src: str) -> str:
    """Remove Lean line (`--`) and block (`/- ... -/`) comments before token checks."""
    out: list[str] = []
    i = 0
    n = len(src)
    block_depth = 0
    while i < n:
        if block_depth > 0:
            if src[i : i + 2] == "/-":
                block_depth += 1
                i += 2
            elif src[i : i + 2] == "-/":
                block_depth -= 1
                i += 2
            else:
                if src[i] == "\n":
                    out.append("\n")
                i += 1
        elif src[i : i + 2] == "/-":
            block_depth = 1
            i += 2
        elif src[i : i + 2] == "--":
            while i < n and src[i] != "\n":
                i += 1
        else:
            out.append(src[i])
            i += 1
    return "".join(out)


def find_lean() -> tuple[str, str]:
    """Locate pinned Lean 4.29.1 executable and return (exe, version_output)."""
    for candidate in filter(None, [os.environ.get("LEAN"), shutil.which("lean")]):
        try:
            out = subprocess.check_output([candidate, "--version"], text=True, timeout=15)
        except (OSError, subprocess.SubprocessError):
            continue
        if f"version {LEAN_VERSION}," in out:
            return candidate, out.strip()
    raise RuntimeError(
        f"Lean {LEAN_VERSION} not found on PATH or LEAN. "
        f"Install the toolchain pinned in formal/lean-toolchain or run "
        f"`uv run --script formal/ci_lean.py`."
    )


def ensure_contract_oleans(lean_exe: str, version_str: str) -> Path:
    """Compile the 7 license contract Lean modules into a content-hashed cache directory."""
    hasher = hashlib.sha256()
    hasher.update(version_str.encode("utf8"))
    for mod in CONTRACT_MODULES:
        path = FORMAL / f"{mod}.lean"
        hasher.update(mod.encode("utf8"))
        hasher.update(path.read_bytes())
    key = hasher.hexdigest()[:16]

    cache_dir = Path(tempfile.gettempdir()) / "fastled-license-oleans" / key
    cache_dir.mkdir(parents=True, exist_ok=True)
    if all((cache_dir / f"{mod}.olean").is_file() for mod in CONTRACT_MODULES):
        return cache_dir

    env = dict(os.environ)
    existing_lp = env.get("LEAN_PATH", "")
    env["LEAN_PATH"] = f"{cache_dir}{os.pathsep}{existing_lp}" if existing_lp else str(cache_dir)

    for mod in CONTRACT_MODULES:
        src_path = FORMAL / f"{mod}.lean"
        olean_path = cache_dir / f"{mod}.olean"
        if olean_path.is_file():
            continue
        tmp_olean = cache_dir / f".{mod}.{os.getpid()}.olean"
        proc = subprocess.run(
            [lean_exe, "-DwarningAsError=true", "-o", str(tmp_olean), str(src_path)],
            cwd=ROOT,
            env=env,
            text=True,
            capture_output=True,
            timeout=float(os.getenv("TIMEOUT", "60")),
        )
        if proc.returncode != 0:
            tmp_olean.unlink(missing_ok=True)
            raise RuntimeError(
                f"Failed to compile contract module {mod}.lean:\n{proc.stdout}{proc.stderr}"
            )
        tmp_olean.replace(olean_path)
    return cache_dir


def check_scenario_source(
    source_text: str,
    label: str,
    *,
    expect_fail: bool = False,
) -> tuple[int, str, str]:
    """Compile a Lean 4 scenario source against the contract and return (exit_code, stdout, err)."""
    stripped = strip_lean_comments(source_text)
    bad = FORBIDDEN_TOKENS_RE.search(stripped)
    if bad is not None:
        msg = (
            f"FAIL {label}: forbidden Lean token {bad.group(1)!r} found; "
            f"scenarios must be proved without sorry/admit/axiom/native_decide."
        )
        return (0 if expect_fail else 1), "", msg

    lean_exe, version_str = find_lean()
    olean_dir = ensure_contract_oleans(lean_exe, version_str)

    env = dict(os.environ)
    existing_lp = env.get("LEAN_PATH", "")
    env["LEAN_PATH"] = f"{olean_dir}{os.pathsep}{existing_lp}" if existing_lp else str(olean_dir)

    with tempfile.TemporaryDirectory() as scratch:
        scenario_file = Path(scratch) / "Scenario.lean"
        scenario_file.write_text(source_text, encoding="utf8")
        proc = subprocess.run(
            [lean_exe, "-DwarningAsError=true", str(scenario_file)],
            cwd=ROOT,
            env=env,
            text=True,
            capture_output=True,
            timeout=float(os.getenv("TIMEOUT", "60")),
        )

    out = proc.stdout.strip().replace(str(scenario_file), label)
    err = proc.stderr.strip().replace(str(scenario_file), label)
    if expect_fail:
        if proc.returncode != 0:
            summary = f"PASS {label}: Lean 4 rejected false claim as expected."
            combined_out = f"{out}\n{summary}".strip() if out else summary
            return 0, combined_out, err
        return (
            1,
            out,
            f"FAIL {label}: expected Lean 4 to reject this scenario, but it compiled cleanly.",
        )

    if proc.returncode == 0:
        summary = (
            f"PASS {label}: verified against FastLED Reciprocal License Lean 4 contract "
            f"(0 sorry, 0 new axioms)."
        )
        combined_out = f"{out}\n{summary}".strip() if out else summary
        return 0, combined_out, err

    fail_msg = f"FAIL {label}: Lean 4 rejected scenario claim (exit {proc.returncode})."
    combined_err = f"{err}\n{fail_msg}".strip() if err else fail_msg
    return 1, out, combined_err


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="uv run --script formal/cli.py check-scenario",
        description="Compile and verify a Lean 4 scenario file against the license contract.",
    )
    parser.add_argument(
        "scenario",
        help="Path to a .lean scenario file, or '-' to read Lean 4 source from stdin.",
    )
    parser.add_argument(
        "--expect-fail",
        action="store_true",
        help="Succeed (exit 0) only when Lean 4 rejects the scenario claim.",
    )
    args = parser.parse_args(argv)

    try:
        if args.scenario == "-":
            source = sys.stdin.read()
            label = "<stdin>"
        else:
            path = Path(args.scenario)
            if not path.is_file():
                print(f"ERROR: scenario file not found: {path}", file=sys.stderr)
                return 2
            source = path.read_text(encoding="utf8")
            label = str(path)
        rc, out, err = check_scenario_source(source, label, expect_fail=args.expect_fail)
    except (RuntimeError, OSError, subprocess.SubprocessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if out:
        print(out)
    if err:
        print(err, file=sys.stderr)
    return rc


if __name__ == "__main__":
    sys.exit(main())
