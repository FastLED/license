#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Run independent Z3 SMT review probes without bash, awk, or diff."""

from __future__ import annotations

import difflib
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP_RECEIPT = HERE.parent / "experiments/rc4_receipt"
VERDICTS = frozenset({"sat", "unsat", "unknown"})
PROBES: tuple[tuple[Path, Path], ...] = (
    (HERE / "probes.smt2", HERE / "expected.txt"),
    (EXP_RECEIPT / "disclosure.smt2", EXP_RECEIPT / "disclosure.txt"),
)


def parse_z3_output(stdout: str) -> str:
    """Extract '<label> <verdict>' lines from raw Z3 stdout."""
    rows: list[str] = []
    label = ""
    for raw in stdout.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line in VERDICTS:
            rows.append(f"{label} {line}")
            label = ""
        elif len(line.split()) == 1:
            label = line
    return "".join(f"{row}\n" for row in rows)


def check_probe(smt_path: Path, expected_path: Path, z3_bin: str) -> int:
    """Execute one SMT2 file with Z3 and compare labeled verdicts against expected."""
    result = subprocess.run(
        [z3_bin, str(smt_path)],
        cwd=HERE,
        text=True,
        encoding="utf8",
        capture_output=True,
        timeout=float(os.getenv("TIMEOUT", "60")),
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"Z3 failed on {smt_path.name} (exit {result.returncode}): "
            f"{result.stdout}{result.stderr}"
        )
    actual = parse_z3_output(result.stdout)
    expected = expected_path.read_text(encoding="utf8")
    if actual != expected:
        diff = "".join(
            difflib.unified_diff(
                expected.splitlines(keepends=True),
                actual.splitlines(keepends=True),
                fromfile=str(expected_path.name),
                tofile=f"{smt_path.name} (actual)",
            )
        )
        raise AssertionError(f"SMT probe mismatch for {smt_path.name}:\n{diff}")
    return len(actual.splitlines())


def run_all(z3_bin: str | None = None) -> int:
    """Run every independent SMT probe table and return total checked verdicts."""
    exe = z3_bin or os.environ.get("Z3", "z3")
    total = 0
    for smt_path, expected_path in PROBES:
        total += check_probe(smt_path, expected_path, exe)
    return total


def main() -> int:
    total = run_all()
    print(f"PASS {total} independent Z3 SMT probes")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (AssertionError, OSError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
