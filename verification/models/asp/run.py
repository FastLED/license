"""Translate integer rows to ground facts and reorder Clingo answers."""
import json
import re
import subprocess
import sys
from pathlib import Path


def evaluate(rows):
    facts = []
    for i, row in enumerate(rows):
        if len(row) != 8 or any(type(x) is not int or abs(x) > 2147483647 for x in row):
            raise ValueError(f"row {i} must contain eight Clingo integers")
        facts.append(f"row({i},{','.join(map(str, row))}).")
    proc = subprocess.run(
        ["clingo", str(Path(__file__).with_name("model.lp")), "-", "--outf=2", "0"],
        input="\n".join(facts), capture_output=True, text=True, check=False,
    )
    if proc.returncode not in (10, 30):
        raise RuntimeError(proc.stderr or proc.stdout)
    witness, = json.loads(proc.stdout)["Call"][0]["Witnesses"]
    result = [None] * len(rows)
    for atom in witness["Value"]:
        match = re.fullmatch(r"answer\((\d+),(\d+)\)", atom)
        i, value = map(int, match.groups())
        if result[i] is not None:
            raise ValueError("duplicate answer")
        result[i] = value
    if None in result:
        raise ValueError("missing answer")
    return result


if __name__ == "__main__":
    print(json.dumps(evaluate(json.load(sys.stdin))))
