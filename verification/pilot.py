"""Recombine independent P2/P3 projections for every five-bit pilot history."""

import itertools
import json
from pathlib import Path

from replay import suite

FIELDS = ("distributed", "commercial", "modified", "preserved", "timely")


def matrix(results):
    lookup = {}
    for case, value in zip(suite(), results, strict=False):
        row = tuple(case["row"])
        if value != case["expected"]:
            raise ValueError(case["id"])
        lookup[row] = value
    out = []
    for bits in itertools.product((0, 1), repeat=5):
        d, c, m, p, t = bits
        out.append(
            dict(zip(FIELDS, bits, strict=True))
            | {
                "notice": lookup[5, d, 0, 0, 0, 0, 0, 0],
                "notice_status": lookup[2, d, p, 0, 0, 0, 0, 0],
                "source": lookup[4, d, c, m, 0, 0, 0, 0],
                "source_status": lookup[3, d, c, m, t, 0, 0, 0],
            }
        )
    for key in ("notice", "source"):
        if {r[key] for r in out} != {0, 2} or {r[key + "_status"] for r in out} != {0, 3, 4}:
            raise ValueError("vacuous proof")
    return out


if __name__ == "__main__":
    import sys

    for file in sys.argv[1:]:
        records = json.loads(Path(file).read_text())
        result = matrix(records[1]["results"])
        print(json.dumps({"model": Path(file).stem, "histories": result}))
