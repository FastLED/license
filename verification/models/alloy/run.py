import json
import os
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
jar = os.environ.get("ALLOY_JAR", "/tmp/legal33/bin/alloy/share/alloy/alloy5.jar")
rows = json.load(sys.stdin)
data = "".join(" ".join(map(str, row)) + "\n" for row in rows)
proc = subprocess.run(
    ["java", "-Djava.awt.headless=true", "-cp", jar, "Batch.java", *sys.argv[1:]],
    cwd=root, input=data, text=True, stdout=subprocess.PIPE, check=True,
)
if sys.argv[1:]:
    print(proc.stdout, end="")
else:
    out = list(map(int, proc.stdout.splitlines()))
    assert len(out) == len(rows)
    print(json.dumps(out))
