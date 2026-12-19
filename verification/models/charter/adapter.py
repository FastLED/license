"""JSON transport for Charter. The only input is a list of integer rows."""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def evaluate(rows):
    with tempfile.NamedTemporaryFile(mode="w", suffix=".charter") as stream:
        stream.write(Path(__file__).with_name("model.charter").read_text())
        for row in rows:
            if len(row) != 8 or not all(type(n) is int for n in row):
                raise ValueError("expected eight integers")
            values = [str(n) if n >= 0 else f"0 - {-n}" for n in row]
            assignments = " ".join(f"+{k}({v})." for k, v in zip("qabcdefg", values, strict=True))
            stream.write("{ " + assignments + " }\n?-verdict(result).\n")
        stream.flush()
        output = subprocess.check_output(
            ["charter", "run", "--out", "json", stream.name], text=True, timeout=115
        )
    answers = []
    for event in map(json.loads, output.splitlines()):
        if event["kind"] == "instances":
            (instance,) = event["instances"]
            answers.append(int(re.fullmatch(r"verdict\((\d+)\)", instance)[1]))
    if len(answers) != len(rows):
        raise RuntimeError("missing query output")
    return answers


if __name__ == "__main__":
    print(json.dumps(evaluate(json.load(sys.stdin))))
