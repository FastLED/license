"""Reproduce cumulative stages in separate processes, keeping raw results."""

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PY = sys.executable
COMMANDS = {
    "lean": ["lean", "--run", "Model.lean"],
    "asp": [PY, "run.py"],
    "legal": ["lean", "--run", "Model.lean"],
    "isa": [PY, "run.py"],
    "catala": [PY, "run.py"],
    "charter": [PY, "adapter.py"],
    "tla": [PY, "run.py"],
    "l4": [PY, "adapter.py"],
    "alloy": [PY, "run.py"],
    "smt": [PY, "adapter.py"],
}


def suite():
    data = subprocess.check_output([PY, ROOT / "review/generate.py"])
    cases = json.loads(data)
    if len({r["id"] for r in cases}) != len(cases):
        raise ValueError("duplicate scenario IDs")
    return cases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("models", nargs="+", choices=COMMANDS)
    parser.add_argument("--through", type=int, default=9, choices=range(1, 10))
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    cases = suite()
    with tempfile.TemporaryDirectory() as temp:
        source = Path(temp) / "cases.json"
        source.write_text(json.dumps(cases))
        for name in args.models:
            records = []
            for level in range(1, args.through + 1):
                result = subprocess.check_output(
                    [
                        PY,
                        ROOT / "runner.py",
                        "--suite",
                        source,
                        "--level",
                        str(level),
                        "--",
                        *COMMANDS[name],
                    ],
                    cwd=ROOT / "models" / name,
                )
                record = json.loads(result)
                print(
                    name,
                    level,
                    record["count"],
                    round(record["seconds"], 3),
                    record["rss_kib"],
                    flush=True,
                )
                records.append(record)
            if args.out:
                args.out.mkdir(exist_ok=True, parents=True)
                (args.out / f"{name}.json").write_text(json.dumps(records) + "\n")


if __name__ == "__main__":
    main()
