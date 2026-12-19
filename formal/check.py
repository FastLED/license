"""Replay the Lean release gate. No policy logic lives in this adapter."""

import hashlib
import itertools
import json
import os
import re
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

HERE = Path("formal")
LEAN = os.getenv("LEAN", "lean")


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def run(*cmd, data="", status=0):
    result = subprocess.run(
        cmd, input=data, text=True, capture_output=True, timeout=float(os.getenv("TIMEOUT", 60))
    )
    if status is not None and result.returncode != status:
        raise ValueError(f"{cmd} returned {result.returncode}: {result.stdout}{result.stderr}")
    return result


def check_sources():
    manifest = json.loads((HERE / "manifest.json").read_text())
    require(
        set(manifest["sha256"])
        == {"LICENSE", "LICENSE-AI-AGENT-INSTRUCTIONS.md", "ai-policy.toml"},
        "manifest",
    )
    for name, digest in manifest["sha256"].items():
        require(hashlib.sha256(Path(name).read_bytes()).hexdigest() == digest, name)
    policy = tomllib.loads(Path("ai-policy.toml").read_text())
    notice = policy["notice"]
    require(
        Path("LICENSE").read_text().strip().endswith(Path(notice["document"]).read_text().strip()),
        "Exhibit C",
    )
    require(
        notice["inclusion_required"]
        and notice["authorization_required_before_publication"]
        and not notice["agent_is_contracting_party"]
        and not notice["agent_guidance_adds_license_conditions"],
        "notice",
    )
    require(
        policy["upstream_report"]["mechanisms"]
        == ["public-pull-request", "public-fork", "public-reproducible-patch"],
        "routes",
    )
    require(
        policy["monetization"]["disclosure_deadline"]
        == "on-or-before-first-event-for-each-version",
        "deadline",
    )
    version = run(LEAN, "--version").stdout
    require("version 4.29.1," in version, version)
    require((HERE / "lean-toolchain").read_text().strip() == "leanprover/lean4:v4.29.1", "pin")


def build(tmp, query):
    modules = ["Domain", "Notice", "Reciprocity"]
    if not query:
        modules += ["Grants", "Distribution", "Remedies", "tests/Commercial", "tests/Rules"]
    audit = []
    for name in modules:
        path = HERE / (name + ".lean")
        src = path.read_text()
        require(not re.search(r"\b(sorry|admit|axiom|native_decide)\b", src), path)
        run(LEAN, "-DwarningAsError=true", "-o", tmp / (path.stem + ".olean"), path)
        audit.extend(re.findall(r"^theorem (\w+)", src, re.M))
    if query:
        return
    proof = tmp / "Audit.lean"
    proof.write_text("import Rules\n" + "".join(f"#print axioms RC3.{n}\n" for n in audit))
    report = run(LEAN, proof).stdout
    for name in audit:
        require(f"RC3.{name}" in report, name)
    for deps in re.findall(r"\[([^]]*)\]", report):
        require(set(deps.split(", ")) <= {"propext", "Classical.choice", "Quot.sound"}, deps)
    print(f"{len(audit)} named proofs audited")


def query_input(raw):
    # Lean's JSON decoder otherwise keeps the last of conflicting authorizations.
    def unique(pairs):
        obj = dict(pairs)
        require(len(obj) == len(pairs), "duplicate_key")
        return obj

    return json.dumps(json.loads(raw, object_pairs_hook=unique), allow_nan=False)


def scenarios():
    try:
        query_input('{"query":"publish","authorized":false,"authorized":true}')
    except ValueError as error:
        require(str(error) == "duplicate_key", error)
    else:
        raise ValueError("conflicting authorization accepted")
    sale = json.loads((HERE / "tests/sale.json").read_text())
    event = sale["events"][0]
    agent = dict(query="publish", authorized=False, confidential=False, ready=True)
    dist = dict(query="distribution", version=1, source1=0, source2=None)
    fork = dict(
        version=7,
        day=20,
        route="fork",
        publicAccess=True,
        complete=True,
        official=True,
        exactBase=True,
        described=False,
    )
    for obj, status, answer in [
        (sale | {"reports": [fork]}, 0, {"verdict": "clear"}),
        (sale | {"reports": [fork, fork | {"day": 1}]}, 2, {"error": "out_of_order"}),
        ({k: v for k, v in sale.items() if k != "events"}, 2, None),
        (sale, 1, {"verdict": "violation"}),
        (sale | {"events": []}, 0, {"verdict": "clear"}),
        (sale | {"events": [event | {"activity": "service"}]}, 3, {"verdict": "review"}),
        (sale | {"events": [event, event | {"day": 1}]}, 2, {"error": "out_of_order"}),
        (sale | {"reports": None}, 2, None),
        (agent, 3, {"advice": "escalate"}),
        (agent | {"authorized": None}, 3, {"advice": "escalate"}),
        (agent | {"authorized": True}, 0, {"advice": "eligible"}),
        (dist, 2, None),
        (dist | {"day": -1}, 2, None),
        (dist | {"day": 0}, 0, {"verdict": "clear"}),
        (dist | {"day": 0, "version": 2}, 1, {"verdict": "violation"}),
        ({"query": "other"}, 2, {"error": "unsupported_query"}),
    ]:
        result = run(
            LEAN, "--run", HERE / "Main.lean", data=query_input(json.dumps(obj)), status=status
        )
        actual = json.loads(result.stdout)
        require(actual == answer if answer else actual.get("error"), (obj, actual))


def pilot():
    rows, expected = [], []
    for d, c, m, p, t in itertools.product((0, 1), repeat=5):
        rows.extend(
            [
                [5, d, 0, 0, 0, 0, 0, 0],
                [2, d, p, 0, 0, 0, 0, 0],
                [4, d, c, m, 0, 0, 0, 0],
                [3, d, c, m, t, 0, 0, 0],
            ]
        )
        due = d and c and m
        expected.extend([2 * d, (4 - p) * d, 2 * due, (4 - t) * due])
    result = run(LEAN, "--run", "verification/models/lean/Model.lean", data=json.dumps(rows))
    require(json.loads(result.stdout) == expected, "pilot histories")


def negatives(tmp):
    path = tmp / "FalseClaim.lean"
    path.write_text((HERE / "tests/FalseClaim.lean.in").read_text())
    result = run(LEAN, path, status=1)
    require("RC3.assess sold = RC3.Verdict.clear\nis false" in result.stdout, result.stdout)
    for name, module, old, new in [
        (
            "conjunction",
            "Reciprocity",
            "r.publicAccess && r.complete",
            "r.publicAccess || r.complete",
        ),
        ("optional", "Notice", "delivery == .other || intact", "true || intact"),
        ("boundary", "Reciprocity", "r.day ≤ due", "r.day < due"),
        ("exception", "Reciprocity", "| .exempt => some false", "| .exempt => some true"),
        ("authority", "Notice", "confirmed != some true", "confirmed == some true"),
        ("patent", "Grants", "| _, _ => .review", "| _, _ => .violation"),
        ("Q25", "Reciprocity", " && decide (r.day ≤ due)", ""),
        ("A", "Reciprocity", "&& elected && conflicts", "&& elected && !conflicts"),
        ("B", "Reciprocity", "min e.day", "max e.day"),
        ("C", "Reciprocity", "=> e.material", "=> if e.retired then some false else e.material"),
    ]:
        src = (HERE / (module + ".lean")).read_text()
        require(src.count(old) == 1, name)
        path = tmp / "Mutant.lean"
        path.write_text(src.replace(old, new))
        result = run(LEAN, path, status=None)
        require(
            result.returncode == 1
            and any(
                msg in result.stdout
                for msg in [
                    "unsolved goals",
                    "is not definitionally equal",
                    "is false",
                    "failed to show",
                    "type mismatch",
                    "Type mismatch",
                ]
            )
            and "Unknown" not in result.stdout,
            (name, result.stdout),
        )
        print(f"rejected {name}")


def main(tmp):
    check_sources()
    os.environ["LEAN_PATH"] = str(tmp)
    query = sys.argv[1:] == ["--query"]
    require(query or not sys.argv[1:], "unknown argument")
    build(tmp, query)
    if query:
        result = run(
            LEAN, "--run", HERE / "Main.lean", data=query_input(sys.stdin.read()), status=None
        )
        print(json.dumps(json.loads(result.stdout)))
        return result.returncode
    scenarios()
    pilot()
    negatives(tmp)
    run("bash", HERE / "review/check.sh")
    print("PASS including 32 pilot histories and independent SMT review")
    return 0


if __name__ == "__main__":
    try:
        with tempfile.TemporaryDirectory() as scratch:
            sys.exit(main(Path(scratch)))
    except (ValueError, OSError, subprocess.TimeoutExpired, KeyError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        sys.exit(2)
