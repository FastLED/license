"""Serialize protocol integers for Isabelle's reflected SML entry point."""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def main():
    rows = json.load(sys.stdin)
    if not isinstance(rows, list) or not all(
        isinstance(row, list) and len(row) == 8 and all(type(x) is int for x in row)
        for row in rows
    ):
        raise ValueError("expected arrays of eight integers")
    here = Path(__file__).resolve().parent
    with TemporaryDirectory() as temp:
        root = Path(temp)
        for name in ("Policy.thy", "Bridge.thy"):
            shutil.copyfile(here / name, root / name)
        shutil.copyfile(os.getenv("CJ_DDL", here.parent / "hol/CJ_DDL.thy"), root / "CJ_DDL.thy")
        dest = root / "results"
        (root / "Batch.thy").write_text(
            "theory Batch imports Bridge begin\n"
            "ML \\<open>\n"
            "val rows = " + json.dumps(rows).replace("-", "~") + " : int list list;\n"
            'val output = space_implode "," (map (Int.toString o Policy.run_row) rows);\n'
            'File.write (Path.explode "' + str(dest) + '") ("[" ^ output ^ "]");\n'
            "\\<close>\nend\n"
        )
        proc = subprocess.run(
            ["isabelle", "process_theories", "-D", temp, "Batch"],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=110,
        )
        if proc.returncode:
            sys.exit(proc.stdout)
        print(dest.read_text().replace("~", "-"))


if __name__ == "__main__":
    main()
