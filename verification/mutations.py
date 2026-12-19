"""One targeted mutation per temp copy. A crash never counts as detection."""

import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from replay import COMMANDS, ROOT, suite

KINDS = ["and-or", "must-may", "deadline", "exemption", "actor", "grant"]
# Each replacement must match a unique site. Proof failures require manual audit.
EDITS = {
    "legal": (
        "Model.lean",
        [
            ("x.distributed && x.commercial", "x.distributed || x.commercial"),
            ("4 => applyRule publication x", "4 => norm .permitted"),
            ("source ≤ b", "source < b"),
            ("education && !product", "education || product"),
            ("12 => if a == 1", "12 => if a == 2"),
            ("22 => if yes a then review", "22 => if yes a then terminated"),
        ],
    ),
    "isa": (
        "Policy.thy",
        [
            ("dist & comm & modified", "(dist | comm) & modified"),
            ("q = 4 then duty (publish (a=1) (b=1) (c=1))", "q = 4 then 1"),
            ("s <= dist))", "s < dist))"),
            ("else if product then 2", "else if product then 0"),
            ("12 then (if a=1", "12 then (if a=2"),
            ("scope = (0::int)", "scope = (if omitted then (9::int) else 0)"),
        ],
    ),
    "charter": (
        "model.charter",
        [
            ("return-duty Is If(a == 1 && b == 1", "return-duty Is If(a == 1 || b == 1"),
            ("q == 4, return-duty", "q == 4, 1"),
            ("publication <= b", "publication < b"),
            ("return-duty == 0 || e == 1", "return-duty == 0"),
            ("authority Is If(a == 2", "authority Is If(a == 1"),
            ("patent Is If(a == 1, 7", "patent Is If(a == 1, 9"),
        ],
    ),
    "catala": (
        "model.catala_en",
        [
            ("publication equals r.a = 1 and r.b = 1", "publication equals (r.a = 1 or r.b = 1)"),
            ("4 consequence equals duty of publication", "4 consequence equals 1"),
            ("source_time <= r.b", "source_time < r.b"),
            ("else if r.e = 1 then 2", "else if r.e = 1 then 0"),
            ("if r.a = 2 then duty of (r.e", "if r.a = 1 then duty of (r.e"),
            (
                "22 consequence equals\n    if r.a = 1 then 7",
                "22 consequence equals\n    if r.a = 1 then 9",
            ),
        ],
    ),
    "lean": (
        "Model.lean",
        [
            ("distributed && commercial", "distributed || commercial"),
            ("4 => duty (source (a == 1) (b == 1) (c == 1))", "4 => permit"),
            ("first ≤ dist", "first < dist"),
            ("else if product then due", "else if product then silent"),
            ("12 => if a = 1", "12 => if a = 2"),
            ("if omitted then review", "if omitted then terminated"),
        ],
    ),
    "smt": (
        "model.smt2",
        [
            ("and (yes dist)", "or (yes dist)"),
            ("(duty (p3 a b c))", "1"),
            ("(<= t dist)", "(< t dist)"),
            ("(yes product) 2", "(yes product) 0"),
            ("= role 2", "= role 1"),
            ("q 22) (ite (yes a) 7", "q 22) (ite (yes a) 9"),
        ],
    ),
    "asp": (
        "model.lp",
        [
            (
                "due(I) :- row(I,3,1,1,1,",
                "due(I) :- row(I,3,1,_,1,_,_,_,_).\ndue(I) :- row(I,3,_,1,1,",
            ),
            ("v(I,2) :- row(I,4,", "v(I,1) :- row(I,4,"),
            ("S<=D", "S<D"),
            ("v(I,2) :- row(I,6,1,1,1,_,1,_,_).", ""),
            ("row(I,12,2,_,_,_,1,_,_)", "row(I,12,3,_,_,_,1,_,_)"),
            ("v(I,7) :- row(I,22", "v(I,9) :- row(I,22"),
        ],
    ),
    "l4": (
        "model.l4",
        [
            ("distributed = 1 AND commercial", "distributed = 1 OR commercial"),
            ("4 THEN duty (p3 a b c)", "4 THEN 1"),
            ("source <= distribution", "source < distribution"),
            ("e = 1 OR d = 0", "d = 0"),
            ("a = 2 THEN duty (e = 1)", "a = 1 THEN duty (e = 1)"),
            ("q = 22 THEN (IF a = 1 THEN 7", "q = 22 THEN (IF a = 1 THEN 9"),
        ],
    ),
    "tla": (
        "Policy.tla",
        [
            (r"dist = 1 /\ paid = 1 /\ mod = 1", r"(dist = 1 \/ paid = 1) /\ mod = 1"),
            ("4 -> Duty(P3(a,b,c))", "4 -> 1"),
            ("t <= deadline", "t < deadline"),
            ("ELSE IF e = 1 THEN 2", "ELSE IF e = 1 THEN 0"),
            ("12 -> IF a = 1", "12 -> IF a = 2"),
            ("q = 22 -> IF a = 1 THEN 7", "q = 22 -> IF a = 1 THEN 9"),
        ],
    ),
    "alloy": (
        "rules.als",
        [
            ("dist = 0 or commercial = 0", "(dist = 0 and commercial = 0)"),
            ("4 => publish[a,b,c,0,0]", "4 => 1"),
            ("src <= b", "src < b"),
            ("edu = 0 or product = 1", "edu = 0"),
            ("12 => (a = 2", "12 => (a = 1"),
            ("22 => (a = 1 => 7", "22 => (a = 1 => 9"),
        ],
    ),
}


def run(name, cases):
    file, edits = EDITS[name]
    rows = json.dumps([c["row"] for c in cases])
    for kind, (before, after) in zip(KINDS, edits, strict=True):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / name
            shutil.copytree(ROOT / "models" / name, root)
            path = root / file
            if name == "alloy" and before not in path.read_text():
                path = root / "pilot.als"
            text = path.read_text()
            if text.count(before) != 1:
                raise ValueError((name, kind, before))
            path.write_text(text.replace(before, after))
            result = subprocess.run(
                COMMANDS[name], input=rows, capture_output=True, cwd=root, text=True, timeout=120
            )
            evidence = dict(name=name, kind=kind, exit=result.returncode)
            if result.returncode:
                evidence["diagnostic"] = (result.stdout + result.stderr).replace(temp, "TEMP")[:600]
                evidence["status"] = "review"
            else:
                actual = json.loads(result.stdout)
                wrong = [
                    (c["id"], c["expected"], a)
                    for a, c in zip(actual, cases, strict=True)
                    if type(a) is not int or a != c["expected"]
                ]
                evidence.update(
                    status="detected" if wrong else "survived",
                    differences=len(wrong),
                    example=wrong[:1],
                )
            print(json.dumps(evidence), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("models", nargs="+", choices=EDITS)
    cases = [c for c in suite() if c["level"] <= 8]
    for model in parser.parse_args().models:
        run(model, cases)
