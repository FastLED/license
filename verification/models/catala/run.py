"""Translate the protocol wire format to Catala's JSON scope interface."""
import json
import subprocess
import sys
from pathlib import Path


def evaluate(rows):
    payload = {"rows": [dict(zip("qabcdefg", row, strict=True)) for row in rows]}
    result = subprocess.run(
        [
            "catala", "interpret", "--no-stdlib", "--disable-warnings",
            "-F", "json", "-s", "Batch", "--input=-",
            str(Path(__file__).with_name("model.catala_en")),
        ],
        input=json.dumps(payload), text=True, stdout=subprocess.PIPE, check=True,
    )
    return list(map(int, json.loads(result.stdout)["verdicts"]))


if __name__ == "__main__":
    print(json.dumps(evaluate(json.load(sys.stdin))))
