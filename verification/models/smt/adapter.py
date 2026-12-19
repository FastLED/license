"""Transport concrete integer rows to the SMT-LIB model using Z3 simplify."""
import json
import subprocess
import sys
from pathlib import Path


def term(n):
    if type(n) is not int:
        raise ValueError("expected integer")
    return str(n) if n >= 0 else f"(- {-n})"


def solve(rows):
    model = Path(__file__).with_name("model.smt2").read_text()
    commands = [
        "(simplify (answer " + " ".join(map(term, row)) + "))" for row in rows
    ]
    output = subprocess.check_output(
        ["z3", "-in", "-smt2"], input=model + "\n".join(commands), text=True
    )
    results = list(map(int, output.splitlines()))
    if len(results) != len(rows):
        raise ValueError("unexpected response count")
    return results


if __name__ == "__main__":
    json.dump(solve(json.load(sys.stdin)), sys.stdout)
    print()
