"""Serialize integer rows as L4 #EVAL calls and read the native JSON results."""
import json
import subprocess
import sys
from pathlib import Path

model = Path(__file__).with_name("model.l4").read_text(encoding="utf-8")
rows = json.load(sys.stdin)
out = []
for start in range(0, len(rows), 512):
    batch = rows[start:start + 512]
    calls = []
    for row in batch:
        if len(row) != 8 or not all(type(x) is int for x in row):
            raise ValueError(row)
        calls.append("#EVAL verdict " + " ".join(f"({x})" for x in row))
    result = subprocess.run(
        ["l4", "run", "/dev/stdin", "--json"],
        input=model + "\n" + "\n".join(calls) + "\n",
        text=True, stdout=subprocess.PIPE, check=True,
    )
    report = json.loads(result.stdout)
    if not report["ok"] or len(report["results"]) != len(batch):
        raise ValueError(report["diagnostics"])
    for item in report["results"]:
        if item["kind"] != "value":
            raise ValueError(item)
        out.append(int(item["value"]))
print(json.dumps(out))
