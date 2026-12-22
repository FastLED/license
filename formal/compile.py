#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Compile .flaw legal logic sources into verified Lean 4 semantics and human legalese."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from formal.lang.ast import validate_program  # noqa: E402
from formal.lang.lean_backend import emit_lean_module, verify_with_lean  # noqa: E402
from formal.lang.legalese import (  # noqa: E402
    compile_clause_explanation,
    compile_document_legalese,
    decompile_document_legalese,
)
from formal.lang.parser import parse_file  # noqa: E402

DEFAULT_SOURCE = _ROOT / "formal/lang/rc3.flaw"
RC4_SOURCE = _ROOT / "formal/lang/rc4.flaw"
GENERATED_LEGALESE = _ROOT / "generated/COMPILED-LEGALESE.md"
GENERATED_RC4_LEGALESE = _ROOT / "generated/rc4-draft/COMPILED-LEGALESE.md"


def _output_for_source(source: Path) -> Path | None:
    resolved = source.resolve()
    if resolved == DEFAULT_SOURCE.resolve():
        return GENERATED_LEGALESE
    if resolved == RC4_SOURCE.resolve():
        return GENERATED_RC4_LEGALESE
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compile .flaw legal logic into verified Lean 4 and human legalese."
    )
    parser.add_argument(
        "source",
        nargs="?",
        type=Path,
        default=DEFAULT_SOURCE,
        help="Path to a .flaw source file (default: formal/lang/rc3.flaw).",
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--check",
        action="store_true",
        help="Verify AST, Lean 4 proofs, legalese round-trip, 41 mutations, and tracked output.",
    )
    mode.add_argument(
        "--write",
        action="store_true",
        help="Verify and write generated/COMPILED-LEGALESE.md.",
    )
    mode.add_argument(
        "--emit-legalese",
        action="store_true",
        help="Compile the .flaw program to idiomatic human legalese on stdout.",
    )
    mode.add_argument(
        "--emit-lean",
        action="store_true",
        help="Compile the .flaw program to a Lean 4 specification module on stdout.",
    )
    mode.add_argument(
        "--explain",
        metavar="SECTION",
        help="Show .flaw AST, compiled human legalese, and Lean theorem for one section.",
    )
    mode.add_argument(
        "--mutate-test",
        action="store_true",
        help="Run the full 41-field AST -> Legalese -> Decompile -> Lean rejection suite.",
    )
    args = parser.parse_args(argv)

    program = parse_file(args.source)
    validate_program(program)

    if args.emit_legalese:
        print(compile_document_legalese(program), end="")
        return 0

    if args.emit_lean:
        print(emit_lean_module(program), end="")
        return 0

    if args.explain:
        print(compile_clause_explanation(program, args.explain))
        return 0

    if args.mutate_test:
        report = verify_with_lean(program, check_mutations=True)
        print(
            f"PASS .flaw compiler: Lean theorem verified, "
            f"{report.mutations_rejected}/{report.mutations_checked} semantic mutations rejected."
        )
        return 0

    legalese = compile_document_legalese(program)
    decompile_document_legalese(legalese)
    report = verify_with_lean(program, check_mutations=True)

    target_out = _output_for_source(args.source)
    if args.write:
        dest = target_out if target_out is not None else GENERATED_LEGALESE
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(legalese, encoding="utf8", newline="\n")
        print(
            f"Wrote {dest.relative_to(_ROOT)} "
            f"(Lean verified; {report.mutations_rejected}/{report.mutations_checked} "
            f"mutations rejected; RC3 SHA-256 matched={report.rc3_sha256_matched})."
        )
        return 0

    # --check
    if target_out is not None:
        if not target_out.is_file():
            raise FileNotFoundError(
                f"Missing {target_out.relative_to(_ROOT)}; "
                f"run 'uv run --script formal/compile.py {args.source} --write'"
            )
        actual = target_out.read_text(encoding="utf8")
        if actual != legalese:
            raise AssertionError(
                f"{target_out.relative_to(_ROOT)} is out of date; "
                f"run 'uv run --script formal/compile.py {args.source} --write'"
            )
    print(
        f"PASS {args.source}: Lean theorem verified, round-trip clean, "
        f"{report.mutations_rejected}/{report.mutations_checked} semantic mutations rejected, "
        f"RC3 SHA-256 matched={report.rc3_sha256_matched}."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
