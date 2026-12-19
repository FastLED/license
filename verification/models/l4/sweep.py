"""Feed complete finite slot products and a bounded time grid to the adapter."""
import json
import subprocess
import sys
from collections import Counter
from itertools import product
from pathlib import Path

domains = {
    "h": (-1, 0, 1, 2, 86399, 86400, 86401, 86402),
    "b": (0, 1), "u": (-1, 0, 1), "a": range(1, 6), "r": (1, 2),
    "t": (0, 1, 2), "s": (-1, 0, 1, 2, 3), "n": (-1, 0, 1),
    "c": (-1, 0, 1, 2, 2591999, 2592000, 2592001, 2592002),
}
slots = (
    "a bb bbbb bbb b bbbub rtss bncb bb bb bb rubbb bbbb bbbb "
    "bb bb bb bbb bbbb bbb bbb b bubb bb bbbbb bbb bb u b bnh"
).split()
# Require witnesses for every claimed outcome, independent of its frequency.
outcomes = (
    "01 034 034 02 02 027 34 489 6L 6L UL 01257 34 02 "
    "034 05 09 034 034 034 034 07 027 027 034 02 034 15 0 2345"
).split()
rows = []
for q, spec in enumerate(slots, 1):
    for data in product(*(domains[key] for key in spec)):
        rows.append([q, *data] + [0] * (7 - len(spec)))
run = subprocess.run(
    [sys.executable, str(Path(__file__).with_name("adapter.py"))],
    input=json.dumps(rows), text=True, stdout=subprocess.PIPE, check=True,
)
counts = [Counter() for _ in slots]
for row, result in zip(rows, json.loads(run.stdout), strict=True):
    counts[row[0] - 1][result] += 1
for q, (seen, need) in enumerate(zip(counts, outcomes, strict=True), 1):
    print(q, dict(sorted(seen.items())))
    if set(seen) != {"0123456789UL".index(ch) for ch in need}:
        raise ValueError(q, seen, need)
print(len(rows), "rows")
