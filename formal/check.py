#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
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

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
EXP_RECEIPT = HERE / "experiments/rc4_receipt"
for p in (HERE, EXP_RECEIPT):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from drill import run_drill  # noqa: E402
from review.check import run_all as run_smt_review  # noqa: E402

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
        require(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name)
    policy = tomllib.loads((ROOT / "ai-policy.toml").read_text())
    notice = policy["notice"]
    require(
        (ROOT / "LICENSE").read_text().strip().endswith(
            (ROOT / notice["document"]).read_text().strip()
        ),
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
    modules = ["Domain", "Notice", "Reciprocity", "History", "experiments/rc4_receipt/Receipt"]
    if not query:
        modules += ["Grants", "Distribution", "Remedies"]
        modules += [
            "tests/Commercial",
            "tests/Rules",
            "tests/Histories",
            "experiments/rc4_receipt/Receipts",
        ]
    audit = []
    for name in modules:
        path = HERE / (name + ".lean")
        src = path.read_text()
        require(not re.search(r"\b(sorry|admit|axiom|native_decide)\b", src), path)
        run(LEAN, "-DwarningAsError=true", "-o", tmp / (path.stem + ".olean"), path)
        current_ns = "Pilot" if path.stem == "Receipt" else "RC3"
        for line in src.splitlines():
            ns_match = re.match(r"^namespace (\w+)", line)
            if ns_match:
                current_ns = ns_match.group(1)
                continue
            thm_match = re.match(r"^theorem (\w+)", line)
            if thm_match:
                audit.append(f"{current_ns}.{thm_match.group(1)}")
    if query:
        return
    proof = tmp / "Audit.lean"
    proof.write_text(
        "import Rules\nimport Histories\nimport Receipts\n"
        + "".join(f"#print axioms {n}\n" for n in audit)
    )
    report = run(LEAN, proof).stdout
    for name in audit:
        require(name in report, name)
    for deps in re.findall(r"\[([^]]*)\]", report):
        require(set(deps.split(", ")) <= {"propext", "Classical.choice", "Quot.sound"}, deps)
    print(f"{len(audit)} named proofs audited")


def query_input(raw):
    # Lean's JSON decoder otherwise keeps the last of conflicting authorizations.
    def unique(pairs):
        obj = dict(pairs)
        require(len(obj) == len(pairs), "duplicate_key")
        return obj

    return json.loads(raw, object_pairs_hook=unique)


def run_query(obj, status=None):
    data = json.dumps(obj, allow_nan=False)
    result = run(LEAN, "--run", HERE / "Main.lean", data=data, status=status)
    if not result.stdout:
        raise ValueError(result.stderr)
    return json.loads(result.stdout), result.returncode


def query(obj, status=None):
    return run_query(obj, status)[0]


def fixture(name):
    path = EXP_RECEIPT / f"{name}.json" if name == "receipt" else HERE / f"tests/{name}.json"
    return query_input(path.read_text())


def expect(obj, status, answer=None):
    actual = query(obj, status)
    if status == 2:
        require(actual == {"error": answer} if answer else actual.get("error"), (obj, actual))
        return

    kind = obj["query"]
    if kind in ("history", "receipt"):
        scope = "rc3.history" if kind == "history" else "rc4.pilot"
        require(actual["scope"] == scope and actual["verdict"] == answer, (obj, actual))
    elif kind == "publish":
        require(actual == {"scope": "rc3.publication_advice", "advice": answer}, (obj, actual))
    else:
        scope = {"release": "rc3.initial_disclosure", "distribution": "benchmark.Q7"}[kind]
        expected = {"scope": scope, "version": obj["version"], "verdict": answer}
        require(actual == expected, (obj, actual))


def audit_scenarios():
    history = fixture("history")
    active = history["versions"][0]
    lost = active["losses"][0]
    healthy = active | {"losses": []}
    initial = history | {"versions": [healthy]}
    sale = history["events"][0]
    both = initial | {"events": [*history["events"], sale | {"version": 8}]}
    expect(history, 1, "violation")
    expect(initial, 0, "clear")
    expect(initial | {"inventoryComplete": False}, 3, "review")
    expect(both, 3, "review")
    expect(both | {"versions": [healthy, healthy | {"version": 8}]}, 1, "violation")
    for invalid in (lost | {"restored": 22}, lost | {"typo": True}):
        version = active | {"losses": [invalid]}
        expect(history | {"versions": [version]}, 2)

    receipt = fixture("receipt")
    expect(receipt, 0, "pass")
    expect(receipt | {"receipt": None}, 1, "fail")
    expect(receipt | {"receipt": receipt["receipt"] | {"typo": True}}, 2)


def scenarios():
    for raw in [
        '{"query":"publish","authorized":false,"authorized":true}',
        '{"query":"release","reports":[{"complete":false,"complete":true}]}',
    ]:
        try:
            query_input(raw)
        except ValueError as error:
            require(str(error) == "duplicate_key", error)
        else:
            raise ValueError("duplicate key accepted")
    sale = fixture("sale")
    event = sale["events"][0]
    withdrawn = fixture("withdrawn")
    fork = withdrawn["reports"][0]
    initial = sale | {"reports": [fork]}
    both = initial | {"events": [event, event | {"version": 8}]}
    expect(withdrawn, 2, "unexpected_fields")
    expect(initial, 0, "clear")
    expect(both, 0, "clear")
    expect(both | {"version": 8}, 1, "violation")
    expect(sale, 1, "violation")
    expect(sale | {"events": []}, 0, "clear")
    expect(sale | {"events": [event | {"activity": "service"}]}, 3, "review")
    expect(sale | {"events": [event | {"cause": "loss"}]}, 2, "unexpected_fields")
    expect(sale | {"reports": [fork | {"withdrawn": True}]}, 2, "unexpected_fields")
    expect(sale | {"reports": [fork, fork | {"day": 1}]}, 2, "out_of_order")
    expect(sale | {"events": [event, event | {"day": 1}]}, 2, "out_of_order")
    expect(sale | {"reports": None}, 2)
    expect(sale | {"reports": [{"version": 7}]}, 2)
    incomplete = event.copy()
    del incomplete["material"]
    expect(sale | {"events": [incomplete]}, 2)
    expect({k: v for k, v in sale.items() if k != "events"}, 2)

    agent = dict(query="publish", authorized=False, confidential=False, ready=True)
    expect(agent | {"approved": True}, 2, "unexpected_fields")
    expect(agent, 3, "escalate")
    expect(agent | {"authorized": None}, 3, "escalate")
    expect(agent | {"authorized": True}, 0, "eligible")

    dist = dict(query="distribution", version=1, source1=0, source2=None)
    expect(dist | {"day": 0, "today": 1}, 2, "unexpected_fields")
    expect(dist, 2)
    expect(dist | {"day": -1}, 2)
    expect(dist | {"day": 0}, 0, "clear")
    expect(dist | {"day": 0, "version": 2}, 1, "violation")
    expect({"query": "other"}, 2, "unsupported_query")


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
    result = run(
        LEAN,
        "--run",
        HERE / "tests/Pilot.lean",
        data=json.dumps(rows),
    )
    require(json.loads(result.stdout) == expected, "pilot histories")


def negatives(tmp):
    path = tmp / "FalseClaim.lean"
    path.write_text((HERE / "tests/FalseClaim.lean.in").read_text())
    result = run(LEAN, path, status=1)
    require("RC3.assess sold = RC3.Verdict.clear\nis false" in result.stdout, result.stdout)
    path = tmp / "Mutant.lean"
    proof_errors = (
        "unsolved goals",
        "is not definitionally equal",
        "is false",
        "failed to show",
        "type mismatch",
        "Type mismatch",
    )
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
        ("notification", "Receipt", "delivery == .confirmed", "true"),
        ("version", "Receipt", "r.version == a.version", "true"),
        ("retention", "Receipt", "r.independent &&", "true &&"),
        ("timing", "Receipt", "decide (r.acceptedAt ≤ a.firstSale)", "true"),
        ("authorization", "Receipt", "r.authorized &&", "true &&"),
        ("Q25", "Reciprocity", " && decide (r.day ≤ due)", ""),
        ("A", "Reciprocity", "&& elected && conflicts", "&& elected && !conflicts"),
        ("B", "Reciprocity", "min e.day", "max e.day"),
        ("C", "Reciprocity", "=> e.material", "=> if e.retired then some false else e.material"),
    ]:
        src_path = (
            EXP_RECEIPT / "Receipt.lean" if module == "Receipt" else HERE / (module + ".lean")
        )
        src = src_path.read_text()
        require(src.count(old) == 1, name)
        if module == "Receipt":
            src += (EXP_RECEIPT / "Receipts.lean").read_text().removeprefix("import Receipt")
        path.write_text(src.replace(old, new, 1))
        report = run(LEAN, path, status=1).stdout
        require(
            "Unknown" not in report and any(msg in report for msg in proof_errors), (name, report)
        )
        print(f"rejected {name}")


def main(tmp):
    check_sources()
    os.environ["LEAN_PATH"] = str(tmp)
    single = sys.argv[1:] == ["--query"]
    require(single or not sys.argv[1:], "unknown argument")
    build(tmp, single)
    if single:
        answer, status = run_query(query_input(sys.stdin.read()))
        print(json.dumps(answer))
        return status
    scenarios()
    audit_scenarios()
    run_drill(tmp, query)
    pilot()
    negatives(tmp)
    smt_count = run_smt_review()
    print(f"PASS including 32 pilot histories and {smt_count} independent SMT review probes")
    return 0


if __name__ == "__main__":
    try:
        with tempfile.TemporaryDirectory() as scratch:
            sys.exit(main(Path(scratch)))
    except (ValueError, OSError, subprocess.SubprocessError, KeyError, AssertionError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        sys.exit(2)
