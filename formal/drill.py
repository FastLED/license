"""Offline loss and delivery tests using only generated files and local Git."""

import json
import os
import subprocess
import sys
from unittest import TestCase
from zipfile import ZipFile

check = TestCase()


def run_drill(tmp, query):
    origin = tmp / "fork"
    version, output = submit(origin)
    inbox, backup = tmp / "inbox", tmp / "backup"
    record = {"project": "demo", "version": version, "recordId": "demo-" + version}
    archive = backup / (record["recordId"] + ".zip")

    def audit(now, receipt, status, verdict, delivery, deposit, payload=archive):
        act = dict(
            query="receipt",
            scope="commercial",
            project="demo",
            version=version,
            firstSale=100,
            asOf=now,
            receipt=receipt,
            available=payload.is_file(),
        )
        result = query(act, status)
        check.assertEqual(
            result,
            dict(
                scope="rc4.pilot",
                verdict=verdict,
                delivery=delivery,
                deposit=deposit,
                available=act["available"],
            ),
        )
        print(f"tick {now}", result)

    queue = tmp / "queue.json"
    check.assertIsNone(enqueue(origin, archive, queue, inbox, record))
    check.assertFalse(queue.exists())
    audit(100, None, 1, "fail", "absent", False)

    backup.mkdir()
    stale = tmp / archive.name
    pack(origin, "base", stale)
    receipt = enqueue(origin, archive, queue, inbox, record)
    origin.rename(tmp / "offline")
    check.assertFalse(origin.exists())
    restored = recover(archive, tmp / "restored", output, version)
    check.assertTrue(restored["complete"])
    receipt.update(restored)
    print("fork offline, rebuilt", record["recordId"], output)
    audit(100, receipt, 3, "pending", "pending", True)

    # Separate replay with the same claimed ID and version but only the base bytes.
    incomplete = recover(stale, tmp / "partial", output, version)
    check.assertFalse(incomplete["complete"])
    audit(100, receipt | incomplete, 1, "fail", "pending", False, stale)

    # Control with working intake and the same independently retained material.
    primary = tmp / "primary"
    primary.mkdir()
    direct = receipt | dict(
        backup=False, failed=False, queued=False, deliveredAt=deliver(primary, record, 100)
    )
    audit(100, direct, 0, "pass", "confirmed", True)

    stuck = tmp / "stuck.json"
    stuck.write_bytes(queue.read_bytes())
    for tick in range(101, 105):
        check.assertIsNone(retry(stuck, inbox, tick))
    state = json.loads(stuck.read_text())
    check.assertEqual(state["attempts"], [101, 102, 103])
    check.assertTrue(state["escalated"])
    audit(104, receipt, 3, "pending", "pending", True)
    print("escalated after three failed retries")

    inbox.mkdir()
    check.assertIsNone(retry(queue, inbox, 101, lose_ack=True))
    (event,) = inbox.iterdir()
    original = event.read_bytes()
    inbox.rename(tmp / "down")
    check.assertIsNone(retry(queue, inbox, 102))
    check.assertIn("retryError", json.loads(queue.read_text()))
    audit(102, receipt, 3, "pending", "pending", True)
    (tmp / "down").rename(inbox)
    check.assertEqual(retry(queue, inbox, 103), 101)
    state = json.loads(queue.read_text())
    check.assertEqual(state["attempts"], [101, 102, 103])
    receipt["deliveredAt"] = state["deliveredAt"]
    check.assertEqual(receipt["deliveredAt"], 101)

    # A project discovering the alert has only the inbox and the backup directory.
    (notice,) = inbox.iterdir()
    check.assertEqual(notice.read_bytes(), original)
    alert = json.loads(notice.read_text())
    check.assertEqual(alert, record | {"at": receipt["deliveredAt"]})
    check.assertEqual(notice.name, alert["recordId"])
    found = backup / (alert["recordId"] + ".zip")
    rebuilt = recover(found, tmp / "discovered", output, alert["version"])
    check.assertEqual(rebuilt, restored)
    print("one inbox event after lost acknowledgment and second outage", receipt["deliveredAt"])
    audit(103, receipt, 0, "pass", "confirmed", True)
    archive.rename(tmp / "archive-unavailable")
    audit(104, receipt, 3, "review", "confirmed", True)


def git(repo, *args):
    # Ignore ambient Git settings, including a parent hook's GIT_INDEX_FILE.
    env = dict(PATH=os.environ["PATH"], GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
    return subprocess.check_output(
        ["git", "-c", "user.name=Demo", "-c", "user.email=demo@example.invalid", *args],
        cwd=repo,
        env=env,
        text=True,
        timeout=10,
    ).strip()


def build(repo):
    return subprocess.check_output([sys.executable, "-I", "build.py"], cwd=repo, timeout=10)


def submit(origin):
    origin.mkdir()
    git(origin, "init", "-q", "-b", "base")
    (origin / "build.py").write_text("print(bytes.fromhex(open('rgb').read()).hex())\n")
    (origin / "rgb").write_text("11 22 33")
    git(origin, "add", ".")
    git(origin, "commit", "-qm", "base")
    git(origin, "switch", "-qc", "submitted")
    (origin / "rgb").write_text("aa bb cc")
    git(origin, "commit", "-qam", "unmerged change")
    return git(origin, "rev-parse", "HEAD^{tree}"), build(origin)


def pack(origin, branch, archive):
    git(origin, "archive", "--format=zip", "-o", str(archive.resolve()), branch)


def recover(archive, dest, output, version):
    # Only unpack and execute this drill's own two synthetic files.
    with ZipFile(archive) as payload:
        check.assertCountEqual(payload.namelist(), ["build.py", "rgb"])
        payload.extractall(dest)
    git(dest, "init", "-q")
    git(dest, "add", ".")
    actual = git(dest, "write-tree")
    rebuilt = build(dest)
    print("reconstructed tree", actual, "build", rebuilt)
    return dict(
        fullSource=(dest / "rgb").is_file(),
        buildInfo=(dest / "build.py").is_file(),
        complete=actual == version and rebuilt == output,
        independent=archive.is_file(),
    )


def deliver(inbox, record, now):
    event = inbox / record["recordId"]
    try:
        with event.open("x") as f:
            json.dump(record | {"at": now}, f)
    except FileExistsError:
        pass
    received = json.loads(event.read_text())
    at = received.pop("at")
    check.assertEqual(received, record)
    return at


def save(queue, state):
    temp = queue.with_suffix(".tmp")
    temp.write_text(json.dumps(state))
    temp.replace(queue)


def enqueue(origin, archive, queue, inbox, record):
    try:
        deliver(inbox, record, 100)
    except FileNotFoundError as error:
        failure = str(error)
    else:
        raise AssertionError("expected official intake outage")
    if not archive.parent.is_dir():
        return None
    pack(origin, "submitted", archive)
    state = dict(record=record, failedAt=100, error=failure, attempts=[], escalated=False)
    save(queue, state)
    saved = json.loads(queue.read_text())
    return saved["record"] | dict(
        acceptedAt=100,
        exactBase=False,
        authorized=True,
        publicAccess=archive.is_file(),
        backup=True,
        failed=bool(saved["error"]),
        queued=queue.is_file(),
        deliveredAt=None,
    )


def retry(queue, inbox, now, lose_ack=False):
    state = json.loads(queue.read_text())
    if state["escalated"] or "deliveredAt" in state:
        return state.get("deliveredAt")
    state["attempts"].append(now)
    try:
        at = deliver(inbox, state["record"], now)
        if not lose_ack:
            state["deliveredAt"] = at
    except FileNotFoundError as error:
        state["retryError"] = str(error)
    state["escalated"] = "deliveredAt" not in state and len(state["attempts"]) >= 3
    save(queue, state)
    return state.get("deliveredAt")
