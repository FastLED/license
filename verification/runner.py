"""Run one isolated candidate per cumulative benchmark stage on Linux."""

import argparse
import json
import os
import resource
import signal
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def evaluate(command, rows, expected, timeout=120):
    with subprocess.Popen(
        command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, start_new_session=True
    ) as process:
        try:
            output, _ = process.communicate(json.dumps(rows), timeout=timeout)
        except subprocess.TimeoutExpired as error:
            os.killpg(process.pid, signal.SIGKILL)
            raise TimeoutError(command) from error
        if process.returncode:
            raise RuntimeError(f"{command} exited {process.returncode}")
    results = json.loads(output)
    if not isinstance(results, list) or len(results) != len(rows) or len(rows) != len(expected):
        raise ValueError("missing or extra verdicts")
    for index, (value, target) in enumerate(zip(results, expected, strict=True)):
        if type(value) is not int or value not in range(12):
            raise ValueError(f"unsupported result {value!r} on row {index}")
        if value != target:
            raise ValueError(f"row {index} {rows[index]} expected {target}, got {value}")
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--level", type=int, choices=range(1, 10), required=True)
    parser.add_argument("--suite", type=Path, default=ROOT / "cases.json")
    parser.add_argument("command", nargs="+")
    args = parser.parse_args()
    cases = [c for c in json.loads(args.suite.read_text()) if c["level"] <= args.level]
    if {c["level"] for c in cases} != set(range(1, args.level + 1)):
        raise ValueError("missing benchmark level")
    start = time.monotonic()
    results = evaluate(args.command, [c["row"] for c in cases], [c["expected"] for c in cases])
    print(
        json.dumps(
            dict(
                level=args.level,
                count=len(results),
                seconds=time.monotonic() - start,
                rss_kib=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
                results=results,
            )
        )
    )


if __name__ == "__main__":
    main()
