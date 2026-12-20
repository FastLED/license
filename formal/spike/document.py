"""Publish the two checked productions as a reviewable, non-operative excerpt."""

from difflib import unified_diff
from pathlib import Path

from formal.spike.clause import render
from formal.spike.permission import Policy, render_policy

OUTPUT = Path("formal/spike/GENERATED.md")


def document(policy: Policy) -> str:
    disclosure = render(policy.deadline)
    exception, instruction = (
        render_policy(policy).removeprefix(disclosure + " ").split(" Assessment instruction. ")
    )
    return f"""# Experimental RC3 excerpt

**Generated and non-operative.** The [draft license](../../LICENSE) controls.
This excerpt covers only initial disclosure and separate permission.

## §11.3(a) Initial disclosure

{disclosure}

## §11.3(g) Separate permission

{exception}

---

## Assessment instruction

The following instruction describes how the model handles uncertainty.

{instruction}

## Regeneration

Generated from the [Lean policy](Permission.lean) and [deadline rule](Clause.lean)
using the [controlled English grammar](permission.py). Edit the sources and run
`uv run python -m formal.spike.check --write` from the repository root.
"""


def sync_document(path: Path, policy: Policy, *, write: bool) -> None:
    expected = document(policy).encode("utf-8")
    actual = path.read_bytes() if path.is_file() else b""
    if actual == expected:
        print(f"Up to date: {path}")
    elif write:
        path.write_bytes(expected)
        print(f"Generated {path}")
    else:
        print(
            "".join(
                unified_diff(
                    actual.decode(errors="replace").splitlines(True),
                    expected.decode().splitlines(True),
                    fromfile=str(path),
                    tofile="generated",
                )
            )
        )
        raise SystemExit(
            f"Stale or missing {path}. Run uv run python -m formal.spike.check --write"
        )
