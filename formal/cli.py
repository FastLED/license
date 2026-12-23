#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Unified PEP 723 CLI for the FastLED Reciprocal License formal engine (zero bash)."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from formal import compile as flaw_compile  # noqa: E402
from formal import scenario as lean_scenario  # noqa: E402
from formal.book.compiler import GROUPS  # noqa: E402
from formal.book.editions import EDITIONS  # noqa: E402
from tools import check_compliance as compliance_checker  # noqa: E402


def _exec_script(script: str, args: list[str]) -> int:
    proc = subprocess.run([sys.executable, str(_ROOT / script), *args], cwd=_ROOT)
    return proc.returncode


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="uv run --script formal/cli.py",
        description="Unified CLI for .flaw compilation, multi-edition generation, and Lean checks.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_compile = sub.add_parser("compile", help="Compile or verify .flaw legal logic sources.")
    p_compile.add_argument("source", nargs="?", help="Optional .flaw file path.")
    cmode = p_compile.add_mutually_exclusive_group(required=True)
    cmode.add_argument("--check", action="store_true")
    cmode.add_argument("--write", action="store_true")
    cmode.add_argument("--emit-legalese", action="store_true")
    cmode.add_argument("--emit-lean", action="store_true")
    cmode.add_argument("--mutate-test", action="store_true")

    p_explain = sub.add_parser(
        "explain", help="Show .flaw AST, compiled legalese, and Lean theorem for a section."
    )
    p_explain.add_argument("section", help="Section identifier, e.g. 11.3(a) or 5.1.")
    p_explain.add_argument("source", nargs="?", help="Optional .flaw file path.")

    p_gen = sub.add_parser(
        "generate", help="Compile or check full multi-edition license & reading aids."
    )
    gmode = p_gen.add_mutually_exclusive_group(required=True)
    gmode.add_argument("--check", action="store_true")
    gmode.add_argument("--write", action="store_true")
    gmode.add_argument("--preview", choices=GROUPS)
    p_gen.add_argument("--edition", choices=(*EDITIONS, "all"), default="all")

    p_diff = sub.add_parser("diff", help="Show semantic and textual diff between two editions.")
    p_diff.add_argument("source_edition", choices=tuple(EDITIONS))
    p_diff.add_argument("target_edition", choices=tuple(EDITIONS))

    sub.add_parser("query", help="Evaluate one JSON compliance request from stdin via Lean 4.")
    p_scen = sub.add_parser(
        "check-scenario",
        help="Compile and verify a Lean 4 scenario file against the license contract.",
    )
    p_scen.add_argument(
        "scenario",
        help="Path to a .lean scenario file, or '-' to read Lean 4 code from stdin.",
    )
    p_scen.add_argument(
        "--expect-fail",
        action="store_true",
        help="Succeed only if Lean 4 rejects the scenario claim (for negative demonstrations).",
    )
    p_comp = sub.add_parser(
        "check-compliance",
        help="Validate a .compliance/<project>.toml breadcrumb (optionally via Lean 4).",
    )
    p_comp.add_argument("path", nargs="?", help="Optional path to breadcrumb TOML file.")
    p_comp.add_argument("--as-of", default=None, help="ISO date YYYY-MM-DD.")
    p_comp.add_argument("--strict-git", action="store_true")
    p_comp.add_argument("--lean", action="store_true")
    sub.add_parser(
        "verify", help="Run the full Lean release gate (proofs, drill, mutations, Z3 SMT)."
    )

    args = parser.parse_args(argv)

    if args.command == "compile":
        fwd: list[str] = []
        if args.source:
            fwd.append(args.source)
        for flag in ("check", "write", "emit_legalese", "emit_lean", "mutate_test"):
            if getattr(args, flag):
                fwd.append("--" + flag.replace("_", "-"))
        return flaw_compile.main(fwd)

    if args.command == "explain":
        fwd = ["--explain", args.section]
        if args.source:
            fwd.append(args.source)
        return flaw_compile.main(fwd)

    if args.command == "generate":
        fwd = ["--edition", args.edition]
        if args.check:
            fwd.append("--check")
        elif args.write:
            fwd.append("--write")
        else:
            fwd.extend(["--preview", args.preview])
        return _exec_script("formal/generate.py", fwd)

    if args.command == "diff":
        return _exec_script(
            "formal/generate.py", ["--diff", args.source_edition, args.target_edition]
        )

    if args.command == "query":
        return _exec_script("formal/check.py", ["--query"])

    if args.command == "check-scenario":
        fwd = [args.scenario]
        if args.expect_fail:
            fwd.append("--expect-fail")
        return lean_scenario.main(fwd)

    if args.command == "check-compliance":
        fwd = []
        if args.path:
            fwd.append(args.path)
        if args.as_of:
            fwd.extend(["--as-of", args.as_of])
        if args.strict_git:
            fwd.append("--strict-git")
        if args.lean:
            fwd.append("--lean")
        return compliance_checker.main(fwd)

    if args.command == "verify":
        return _exec_script("formal/check.py", [])

    return 2


if __name__ == "__main__":
    sys.exit(main())
