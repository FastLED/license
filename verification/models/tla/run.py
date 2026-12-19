"""Run TLC on one JSON batch. Policy and verdict computation live in Policy.tla."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

rows = json.load(sys.stdin)
if not isinstance(rows, list) or not all(
    isinstance(row, list) and len(row) == 8
    and all(type(x) is int and abs(x) <= 2147483647 for x in row)
    for row in rows
):
    raise ValueError("expected an array of eight-integer rows within TLC bounds")

literals = ",\n".join("<<" + ",".join(map(str, row)) + ">>" for row in rows)
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    shutil.copyfile(Path(__file__).with_name("Policy.tla"), root / "Policy.tla")
    (root / "Batch.tla").write_text(
        "---- MODULE Batch ----\nEXTENDS Policy, TLC\n"
        f"Rows == <<{literals}>>\n"
        "VARIABLE i\nInit == i = 0\nNext == i' = i\n"
        'Output == \\A k \\in DOMAIN Rows : PrintT(<<"ROW", k, Verdict(Rows[k])>>)\n'
        "====\n"
    )
    (root / "Batch.cfg").write_text("INIT Init\nNEXT Next\nINVARIANT Output\n")
    proc = subprocess.run(
        ["tlc", "-workers", "1", "Batch"], cwd=root, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120
    )
    matches = re.findall(r'<<"ROW",\s*(\d+),\s*(\d+)>>', proc.stdout)
    results = {int(i): int(value) for i, value in matches}
    if proc.returncode or set(results) != set(range(1, len(rows) + 1)):
        sys.exit(proc.stdout)
    print(json.dumps([results[i] for i in range(1, len(rows) + 1)]))
