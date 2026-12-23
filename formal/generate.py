#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Compile the complete review candidate, or check the tracked outputs."""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import cast

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from formal.book.compiler import (  # noqa: E402
    COMMIT,
    GROUPS,
    PIN,
    assemble,
    audit,
    load,
    preview,
    recover,
    write_or_check,
)
from formal.book.editions import (  # noqa: E402
    EDITIONS,
    build_edition,
    check_compatibility,
    diff_editions,
)
from formal.book.fast_exit import render_fast_exit  # noqa: E402
from formal.book.grammar import WORDS  # noqa: E402
from formal.book.guide import guide, interactive, markdown  # noqa: E402
from formal.book.readability import (  # noqa: E402
    check_readability,
    render_readability_markdown,
)
from formal.book.reader import (  # noqa: E402
    render_human_coverage,
    render_landing_html,
    render_reader_html,
)
from formal.book.review_packet import render_review_packet  # noqa: E402

MODULES = (
    "Domain",
    "Reciprocity",
    "History",
    "Grants",
    "Distribution",
    "Remedies",
    "Notice",
    "book/Policy",
    "book/Normative",
    "book/Rules",
    "book/Scenarios",
    "book/Guide",
    "book/FastExit",
)
PROGRAM = ("--run", "formal/book/Export.lean")


def transport(values: dict[str, str]) -> str:
    return json.dumps(
        [{"id": k, "value": v} for k, v in values.items()], sort_keys=True, separators=(",", ":")
    )


def build(scratch: str, group: str | None = None) -> tuple[str, str]:
    def lean(*args: str, payload: str = "", reject: str = "") -> str:
        result = subprocess.run(
            [os.environ.get("LEAN", "lean"), "-DwarningAsError=true", *args],
            env={**os.environ, "LEAN_PATH": scratch},
            text=True,
            encoding="utf8",
            input=payload,
            capture_output=True,
            timeout=120,
        )
        if reject and result.returncode and reject in result.stdout + result.stderr:
            return "rejected"
        if result.returncode or reject:
            raise RuntimeError(
                f"{args} failed expectation {reject}: {result.stdout}{result.stderr}"
            )
        return result.stdout.strip()

    version = Path("formal/lean-toolchain").read_text().strip().split(":v")[1]
    if f"version {version}," not in lean("--version"):
        raise RuntimeError(f"requires Lean {version}")
    for module in MODULES:
        target = Path(scratch) / (Path(module).name + ".olean")
        output = lean("-o", str(target), f"formal/{module}.lean")
        if output and not group:
            print(output)
    exported = lean(*PROGRAM, "export")
    fields = cast(list[dict[str, str]], json.loads(exported))
    rules = {item["id"]: item["value"] for item in fields}
    if transport(rules) != exported:
        raise ValueError("noncanonical export")
    if group:
        return preview(group, rules), ""
    book = load()
    text = assemble(book, rules)
    recovered = recover(book, text)
    if lean(*PROGRAM, "check", payload=transport(recovered)) != "ok":
        raise ValueError("recovery failed")
    batch_payloads: list[str] = []
    expected_reasons: list[tuple[str, str]] = []
    for key, choices in WORDS.items():
        alternative = next(value for value in choices if value != rules[key])
        mutant = rules | {key: alternative}
        reading = recover(book, assemble(book, mutant))
        if reading != mutant:
            raise ValueError(f"unreadable mutation: {key}")
        reason = (
            "unsupported reference" if key in ("source", "route") else "recovered rule mismatch"
        )
        batch_payloads.append(transport(reading))
        expected_reasons.append((key, reason))
    results = lean(*PROGRAM, "check-batch", payload="\n".join(batch_payloads) + "\n").splitlines()
    if len(results) != len(expected_reasons):
        raise RuntimeError(f"unexpected batch count {len(results)} != {len(expected_reasons)}")
    for (key, reason), outcome in zip(expected_reasons, results, strict=True):
        if outcome != f"err:{reason}":
            raise RuntimeError(f"mutation {key} expected err:{reason}, got {outcome!r}")
    rows = audit(book, text)
    print(f"{len(rows)} units verified, {len(rules)} rule edits rejected")
    return text, coverage(rows)


def coverage(rows: list[str]) -> str:
    return (
        f"""# RC3 generation record

**Experimental review build.** The [generated instrument](LICENSE) reproduces
the [frozen draft](https://github.com/FastLED/license/blob/{COMMIT}/LICENSE)
byte for byte, including layout and the informational guide. No new license
version or adoption is implied. [Attorney review](../LEGAL-REVIEW.md) is separate.

- SHA-256 `{PIN}`
- {len(rows)}/{len(rows)} units assembled, in order, and checked against independent spans.
- {len(WORDS)}/{len(WORDS)} variable rule fields recovered and checked by Lean.
  See [proof scope](../formal/book/PROOFS.md) and [scenarios](../formal/book/SCENARIOS.md).
- All fixed language is compared verbatim, including the text around rule fields.
  The dash means no variable field in that unit. Text coverage is independent of
  semantic proof. See [AI audit findings](../formal/book/AI-AUDIT.md).
- [Proof scope](../formal/book/PROOFS.md) identifies required facts, executable
  projections, prose and unresolved review questions. MPL-10.3 refers to the
  [original MPL](../MPL-2.0.txt). Guide entries are informational.

## Ordered inventory

Each row links to the exact output lines and editable multiline clause source.
[inventory.tsv](../formal/book/inventory.tsv) tracks semantic unit IDs, groups,
roles, and rule placements without hardcoded byte offsets, while
[rc3_golden.tsv](../formal/book/rc3_golden.tsv) pins per-unit RC3 digests.
Term IDs index literal uses of defined terms, including the definitions
themselves. Model scope links to the closest clause evidence. A projection
covers selected consequences, input/review identifies a fact-sensitive decision,
and prose depends on textual review. Every row passed byte comparison. None
implies attorney approval.

| Unit | Source | Role | Lean fields | References | Term IDs | Model scope |
| --- | --- | --- | --- | --- | --- | --- |
"""
        + "\n".join(rows)
        + "\n"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--write", action="store_true")
    modes.add_argument("--check", action="store_true")
    modes.add_argument("--preview", choices=GROUPS, help="print a partial section without writing")
    modes.add_argument(
        "--diff",
        nargs=2,
        metavar=("FROM", "TO"),
        help="print a human-readable semantic and textual diff between two registered editions",
    )
    parser.add_argument(
        "--edition",
        choices=(*EDITIONS, "all"),
        default="rc3",
        help="target edition to compile or check (default: rc3)",
    )
    args = parser.parse_args()
    with TemporaryDirectory() as scratch:
        if args.diff:
            src_id, dst_id = args.diff
            if src_id not in EDITIONS or dst_id not in EDITIONS:
                raise SystemExit(f"unknown edition in --diff: {src_id}, {dst_id}")
            _, _ = build(scratch, None)
            base_rules = recover(load(), build_edition(EDITIONS["rc3"], {
                k: next(iter(v)) for k, v in WORDS.items()
            }).text)
            src = build_edition(EDITIONS[src_id], base_rules)
            dst = build_edition(EDITIONS[dst_id], base_rules)
            print(diff_editions(src, dst), end="")
            return
        text, _report = build(scratch, args.preview)
        if args.preview:
            print(text, end="")
            return
        rc3_rules = recover(load(), text)
        targets = list(EDITIONS) if args.edition == "all" else [args.edition]
        if "rc3" in targets:
            if text != Path("LICENSE").read_text(encoding="utf8"):
                raise ValueError("compiled RC3 does not match root LICENSE byte-for-byte")
            rc3_compiled = build_edition(EDITIONS["rc3"], rc3_rules)
            rc4_compiled = build_edition(EDITIONS["rc4-draft"], rc3_rules)
            tree = guide(rc3_rules, spans=rc3_compiled.spans, version_label="1.0-rc3")
            # Verify zero-network HTML views compile cleanly (deployed by pages.yml).
            if not (
                interactive(tree, version_label="1.0-rc3")
                and render_reader_html(rc3_compiled)
                and render_landing_html()
            ):
                raise RuntimeError("empty HTML view rendered")
            rc3_fast = render_fast_exit(rc3_compiled)
            write_or_check(Path("LICENSE-FAST.txt"), rc3_fast, args.write)
            for name, content in [
                ("COVERAGE.md", render_human_coverage(rc3_compiled)),
                (
                    "QUICKSTART.md",
                    markdown(tree, version_label="1.0-rc3", license_href="../LICENSE"),
                ),
                ("LICENSE-FAST.txt", rc3_fast),
                ("REVIEW-PACKET.md", render_review_packet(rc3_compiled, rc4_compiled)),
            ]:
                write_or_check(Path("generated") / name, content, args.write)
        for ed_id in targets:
            if ed_id == "rc3":
                continue
            rc3_compiled = build_edition(EDITIONS["rc3"], rc3_rules)
            compiled = build_edition(EDITIONS[ed_id], rc3_rules)
            compat = check_compatibility(rc3_compiled, compiled)
            if not compat.ok:
                raise ValueError(
                    f"compatibility violations for {ed_id}: " + "; ".join(compat.violations)
                )
            rc3_readability = check_readability(rc3_compiled)
            readability = check_readability(compiled)
            if not readability.ok:
                details = "; ".join(f"{f.code}({f.unit})" for f in readability.findings)
                raise ValueError(f"readability lint failed for {ed_id}: {details}")
            lean_bin = os.environ.get("LEAN", "lean")
            res = subprocess.run(
                [lean_bin, "-DwarningAsError=true", *PROGRAM, "check-valid"],
                env={**os.environ, "LEAN_PATH": scratch},
                text=True,
                encoding="utf8",
                input=transport(compiled.rules),
                capture_output=True,
                timeout=120,
            )
            if res.returncode or res.stdout.strip() != "ok":
                raise RuntimeError(
                    f"Lean check-valid failed for {ed_id}: {res.stdout}{res.stderr}"
                )
            write_or_check(compiled.edition.output_dir / "LICENSE", compiled.text, args.write)
            ed_tree = guide(
                compiled.rules,
                spans=compiled.spans,
                version_label=compiled.edition.version_label,
            )
            write_or_check(
                compiled.edition.output_dir / "QUICKSTART.md",
                markdown(
                    ed_tree,
                    version_label=compiled.edition.version_label,
                    license_href="LICENSE",
                ),
                args.write,
            )
            write_or_check(
                compiled.edition.output_dir / "DIFF-FROM-RC3.md",
                diff_editions(rc3_compiled, compiled),
                args.write,
            )
            write_or_check(
                compiled.edition.output_dir / "READABILITY.md",
                render_readability_markdown(rc3_readability, readability, ed_id),
                args.write,
            )
            write_or_check(
                compiled.edition.output_dir / "LICENSE-FAST.txt",
                render_fast_exit(compiled),
                args.write,
            )


if __name__ == "__main__":
    main()
