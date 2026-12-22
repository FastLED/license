#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Replay the experimental, non-operative §11.3(a,g) translation from the repo root."""

import argparse
import json
import os
import subprocess
import sys
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import cast

_ROOT = Path(__file__).resolve().parent.parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from formal.spike.clause import Rule, parse, render  # noqa: E402
from formal.spike.document import OUTPUT, sync_document  # noqa: E402
from formal.spike.permission import DELEGATE, Policy, parse_policy, render_policy  # noqa: E402


def replay(directory: str) -> Policy:
    def lean(*args: str, data: str = "", reject: bool = False) -> str:
        result = subprocess.run(
            [os.environ.get("LEAN", "lean"), "-DwarningAsError=true", *args],
            env={**os.environ, "LEAN_PATH": directory},
            input=data,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
        if reject and result.returncode and "recovered rule mismatch" in result.stdout:
            return "rejected by Lean"
        if reject or result.returncode:
            raise RuntimeError(f"unexpected Lean result for {args}: {result.stdout}")
        return result.stdout

    print("Experimental, non-operative. Initial disclosure and separate permission.", flush=True)
    version = lean("--version")
    if "version 4.29.1," not in version:
        raise RuntimeError(version)
    print(version.strip())
    for module in (
        "Domain",
        "Reciprocity",
        "spike/Clause",
        "spike/Cases",
        "spike/Permission",
        "spike/PermissionCases",
    ):
        name = module.split("/")[-1]
        print(lean("-o", f"{directory}/{name}.olean", f"formal/{module}.lean"), end="")

    program = ("--run", "formal/spike/Main.lean")
    exported = cast(list[dict[str, str]], json.loads(lean(*program, "export")))
    rules = [Rule(**fields) for fields in exported]
    sentences = [render(rule) for rule in rules]
    recovered: list[Rule] = []
    for rule, sentence in zip(rules, sentences, strict=True):
        if sentence.encode() != render(rule).encode():
            raise RuntimeError("nondeterministic rendering")
        recovered.append(parse(sentence))
        print(rule, sentence, "parsed as", recovered[-1], sep="\n")

    def encode(items: list[Rule]) -> str:
        return json.dumps([asdict(item) for item in items])

    print(lean(*program, "check", data=encode(recovered)))
    for old, new in [("earliest", "latest"), ("on or before", "before")]:
        changed = parse(sentences[0].replace(old, new))
        payload = encode([changed, *recovered[1:]])
        print(old, "→", new, lean(*program, "check", data=payload, reject=True))

    permission = ("--run", "formal/spike/PermissionMain.lean")
    fields = cast(dict[str, object], json.loads(lean(*permission, "export")))
    deadline = Rule(**cast(dict[str, str], fields["deadline"]))
    policy = Policy(deadline, cast(bool, fields["delegated"]))
    text = render_policy(policy)
    if text.encode() != render_policy(policy).encode():
        raise RuntimeError("nondeterministic policy rendering")
    parsed = parse_policy(text)
    print(policy, text, "parsed as", parsed, sep="\n", flush=True)
    print(lean(*permission, "check", data=json.dumps(asdict(parsed))))
    for old, new in [(DELEGATE, ""), ("earliest", "latest"), ("on or before", "before")]:
        edited = parse_policy(text.replace(old, new))
        print(
            "policy edit",
            old,
            lean(*permission, "check", data=json.dumps(asdict(edited)), reject=True),
            flush=True,
        )
    subprocess.run(["uv", "run", "pytest", "-v", "formal/spike"], check=True)
    return parsed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="refresh the tracked English excerpt")
    args = parser.parse_args()
    with TemporaryDirectory() as scratch:
        checked = replay(scratch)
    sync_document(OUTPUT, checked, write=args.write)
