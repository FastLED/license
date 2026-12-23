#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Deterministically build the GitHub Pages static site bundle (zero bash, zero network)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from formal.book.compiler import PIN, digest  # noqa: E402
from formal.book.editions import (  # noqa: E402
    EDITIONS,
    build_edition,
    check_compatibility,
    diff_editions,
)
from formal.book.fast_exit import render_fast_exit, render_llms_txt  # noqa: E402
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
from formal.lang.lean_backend import to_slots  # noqa: E402
from formal.lang.legalese import compile_document_legalese  # noqa: E402
from formal.lang.parser import parse_file  # noqa: E402


def build_site(output_dir: Path) -> list[Path]:
    """Compile the complete static Pages site into output_dir and verify RC3 byte-identity."""
    program = parse_file(_ROOT / "formal/lang/rc3.flaw")
    rules = to_slots(program)

    rc3 = build_edition(EDITIONS["rc3"], rules)
    if digest(rc3.text) != PIN:
        raise ValueError(f"RC3 digest mismatch: expected {PIN}, got {digest(rc3.text)}")
    if rc3.text != (_ROOT / "LICENSE").read_text(encoding="utf8"):
        raise ValueError("Compiled RC3 does not match root LICENSE byte-for-byte")

    rc4 = build_edition(EDITIONS["rc4-draft"], rules)
    compat = check_compatibility(rc3, rc4)
    if not compat.ok:
        raise ValueError("RC4 compatibility failed: " + "; ".join(compat.violations))
    rc3_read = check_readability(rc3)
    rc4_read = check_readability(rc4)
    if not rc4_read.ok:
        raise ValueError("RC4 readability failed")

    rc3_tree = guide(rules, spans=rc3.spans, version_label="1.0-rc3")
    rc4_tree = guide(rc4.rules, spans=rc4.spans, version_label="1.0-rc4-draft")

    rc3_quickstart = markdown(rc3_tree, version_label="1.0-rc3", license_href="LICENSE")
    rc3_fast = render_fast_exit(rc3)
    rc4_fast = render_fast_exit(rc4)

    files: dict[str, str] = {
        "index.html": render_landing_html(),
        "cli.py": (_ROOT / "tools/fastled_license.py").read_text(encoding="utf8"),
        "READER.html": render_reader_html(rc3),
        "DECISION.html": interactive(rc3_tree, version_label="1.0-rc3"),
        "LICENSE": rc3.text,
        "QUICKSTART.md": rc3_quickstart,
        "fast.txt": rc3_fast,
        "llms.txt": render_llms_txt(),
        "v1.0-rc3/fast.txt": rc3_fast,
        "v1.0-rc3/LICENSE": rc3.text,
        "v1.0-rc3/QUICKSTART.md": rc3_quickstart,
        "COVERAGE.md": render_human_coverage(rc3),
        "COMPILED-LEGALESE.md": compile_document_legalese(program),
        "REVIEW-PACKET.md": render_review_packet(rc3, rc4),
        "rc4-draft/LICENSE": rc4.text,
        "rc4-draft/fast.txt": rc4_fast,
        "rc4-draft/QUICKSTART.md": markdown(
            rc4_tree, version_label="1.0-rc4-draft", license_href="LICENSE"
        ),
        "rc4-draft/DIFF-FROM-RC3.md": diff_editions(rc3, rc4),
        "rc4-draft/READABILITY.md": render_readability_markdown(rc3_read, rc4_read, "rc4-draft"),
    }

    written: list[Path] = []
    for rel, content in files.items():
        dest = output_dir / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf8", newline="\n")
        written.append(dest)
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=_ROOT / "_site",
        help="Output directory for the GitHub Pages static bundle (default: _site).",
    )
    args = parser.parse_args(argv)
    written = build_site(args.output)
    print(f"Built {len(written)} deterministic GitHub Pages files in {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
