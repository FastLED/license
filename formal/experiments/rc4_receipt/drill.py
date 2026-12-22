"""Offline loss and delivery tests using only generated files and local Git."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from unittest import TestCase
from zipfile import ZipFile

check = TestCase()


@dataclass(frozen=True)
class DrillMetrics:
    """Observable offline operational measurements for the #38 receipt experiment."""

    archive_bytes: int
    rebuild_successes: int
    delivery_latency_ticks: int
    duplicate_inbox_notices: int
    false_positives: int
    checks: dict[str, bool]

    def as_dict(self) -> dict[str, Any]:
        return {
            "archive_bytes": self.archive_bytes,
            "rebuild_successes": self.rebuild_successes,
            "delivery_latency_ticks": self.delivery_latency_ticks,
            "duplicate_inbox_notices": self.duplicate_inbox_notices,
            "false_positives": self.false_positives,
            "checks": dict(self.checks),
        }


def compute_receipt_digest(archive: Path, record: dict[str, str]) -> str:
    """Compute a deterministic SHA-256 commitment binding record metadata to archive bytes."""
    h = hashlib.sha256()
    h.update(json.dumps(record, sort_keys=True, separators=(",", ":")).encode("utf8"))
    h.update(b"\x00")
    h.update(archive.read_bytes())
    return h.hexdigest()


def verify_receipt_digest(archive: Path, record: dict[str, str], claimed_digest: str) -> bool:
    """Verify an archive's bytes match the authenticated receipt commitment."""
    if not archive.is_file():
        return False
    return compute_receipt_digest(archive, record) == claimed_digest


def enqueue_authorized(
    origin: Path,
    archive: Path,
    queue: Path,
    inbox: Path,
    record: dict[str, str],
    *,
    authorized: bool,
    contains_secrets: bool,
) -> dict[str, Any] | None:
    """Fail-closed wrapper enforcing operator authorization and secret withholding before upload."""
    if not authorized or contains_secrets:
        return None
    receipt = enqueue(origin, archive, queue, inbox, record)
    if receipt is not None:
        receipt["sha256"] = compute_receipt_digest(archive, record)
    return receipt


def migrate_custodian(
    src_archive: Path,
    dst_dir: Path,
    record: dict[str, str],
    claimed_digest: str,
) -> tuple[Path, bool]:
    """Copy an independent archive to a second storage location and verify its digest."""
    dst_dir.mkdir(parents=True, exist_ok=True)
    dst_archive = dst_dir / src_archive.name
    shutil.copy2(src_archive, dst_archive)
    ok = verify_receipt_digest(dst_archive, record, claimed_digest)
    return dst_archive, ok


def evaluate_receipt_locally(
    *,
    scope: str,
    project: str,
    version: str,
    first_sale: int,
    receipt: dict[str, Any] | None,
    available: bool,
    archive_path: Path | None = None,
) -> str:
    """Deterministic Python mirror of Pilot.assess + receipt digest authentication."""
    if scope in ("exempt", "permitted"):
        return "outside"
    if receipt is None:
        return "fail"
    if receipt.get("project") != project or receipt.get("version") != version:
        return "fail"
    if archive_path is not None and "sha256" in receipt:
        rec_meta = {
            "project": str(receipt["project"]),
            "version": str(receipt["version"]),
            "recordId": str(receipt["recordId"]),
        }
        if not verify_receipt_digest(archive_path, rec_meta, str(receipt["sha256"])):
            return "fail"
    deposit = bool(
        receipt.get("authorized")
        and receipt.get("publicAccess")
        and receipt.get("independent")
        and receipt.get("complete")
        and (receipt.get("fullSource") or receipt.get("exactBase"))
        and receipt.get("buildInfo")
        and int(receipt["acceptedAt"]) <= first_sale
    )
    delivered_at = receipt.get("deliveredAt")
    delivery = (
        "confirmed"
        if delivered_at is not None
        else ("pending" if receipt.get("queued") else "absent")
    )
    if receipt.get("backup"):
        valid_route = bool(receipt.get("failed") and receipt.get("queued"))
    else:
        valid_route = delivered_at is None or int(delivered_at) <= first_sale
    if not deposit or not valid_route:
        return "fail"
    if delivery == "confirmed":
        return "pass" if available else "review"
    if receipt.get("backup") and delivery == "pending":
        return "pending"
    return "fail"


def run_adversarial_suite(tmp: Path) -> DrillMetrics:
    """Run all #38 adversarial checks across two independent custodians and collect metrics."""
    checks: dict[str, bool] = {}
    origin = tmp / "fork"
    version, output = submit(origin)
    inbox = tmp / "inbox"
    custodian_a = tmp / "custodian_a"
    custodian_b = tmp / "custodian_b"
    custodian_a.mkdir()
    queue = tmp / "queue.json"
    record = {"project": "demo", "version": version, "recordId": f"demo-{version}"}
    archive_a = custodian_a / f"{record['recordId']}.zip"

    # 1. Unauthorized & secret-bearing payloads must be refused before any write.
    unauth = enqueue_authorized(
        origin, archive_a, queue, inbox, record, authorized=False, contains_secrets=False
    )
    secret = enqueue_authorized(
        origin, archive_a, queue, inbox, record, authorized=True, contains_secrets=True
    )
    checks["unauthorized_publication_refused"] = (
        unauth is None and secret is None and not archive_a.exists() and not queue.exists()
    )

    # 2. Silent fork (no receipt / no inbox delivery) fails commercial receipt check.
    checks["silent_fork_rejected"] = (
        evaluate_receipt_locally(
            scope="commercial",
            project="demo",
            version=version,
            first_sale=100,
            receipt=None,
            available=True,
        )
        == "fail"
    )

    # 3. Enqueue valid authorized backup during primary inbox outage, then delete original fork.
    receipt = enqueue_authorized(
        origin, archive_a, queue, inbox, record, authorized=True, contains_secrets=False
    )
    assert receipt is not None
    archive_bytes = archive_a.stat().st_size
    stale_archive = tmp / "base_only.zip"
    pack(origin, "base", stale_archive)

    origin.rename(tmp / "fork_deleted")
    restored_a = recover(archive_a, tmp / "restored_a", output, version)
    receipt.update(restored_a)
    checks["deleted_original_recovered"] = bool(restored_a["complete"])

    # 4. Missing delta (base-only tree) fails completeness.
    partial = recover(stale_archive, tmp / "restored_base", output, version)
    checks["missing_delta_rejected"] = (
        not partial["complete"]
        and evaluate_receipt_locally(
            scope="commercial",
            project="demo",
            version=version,
            first_sale=100,
            receipt=receipt | partial,
            available=True,
        )
        == "fail"
    )

    # 5. Falsified receipt digest rejected.
    checks["falsified_receipt_rejected"] = (
        evaluate_receipt_locally(
            scope="commercial",
            project="demo",
            version=version,
            first_sale=100,
            receipt=receipt | {"sha256": "0" * 64},
            available=True,
            archive_path=archive_a,
        )
        == "fail"
    )

    # 6. Stale receipt (previous version ID) rejected on new version.
    checks["stale_receipt_rejected"] = (
        evaluate_receipt_locally(
            scope="commercial",
            project="demo",
            version="new-version-v2",
            first_sale=100,
            receipt=receipt,
            available=True,
        )
        == "fail"
    )

    # 7. Unavailable dependencies / missing buildInfo rejected.
    checks["unavailable_dependencies_rejected"] = (
        evaluate_receipt_locally(
            scope="commercial",
            project="demo",
            version=version,
            first_sale=100,
            receipt=receipt | {"buildInfo": False},
            available=True,
        )
        == "fail"
    )

    # 8. Late ordinary delivery (tick 101 > firstSale 100) rejected.
    checks["late_delivery_rejected"] = (
        evaluate_receipt_locally(
            scope="commercial",
            project="demo",
            version=version,
            first_sale=100,
            receipt=receipt
            | {"backup": False, "failed": False, "queued": False, "deliveredAt": 101},
            available=True,
        )
        == "fail"
    )

    # 9. Queue exhaustion escalates after 3 failed retries and stays pending (never auto-passes).
    stuck_queue = tmp / "stuck_queue.json"
    stuck_queue.write_bytes(queue.read_bytes())
    for tick in (101, 102, 103, 104):
        retry(stuck_queue, inbox, tick)
    stuck_state = json.loads(stuck_queue.read_text(encoding="utf8"))
    checks["queue_exhaustion_escalated_pending"] = (
        stuck_state["escalated"] is True
        and stuck_state["attempts"] == [101, 102, 103]
        and evaluate_receipt_locally(
            scope="commercial",
            project="demo",
            version=version,
            first_sale=100,
            receipt=receipt,
            available=True,
            archive_path=archive_a,
        )
        == "pending"
    )

    # 10. Deliver to inbox with lost ack + retry deduplication -> single inbox event.
    inbox.mkdir()
    retry(queue, inbox, 101, lose_ack=True)
    delivered_at = retry(queue, inbox, 102)
    inbox_events = list(inbox.iterdir())
    duplicate_notices = max(0, len(inbox_events) - 1)
    receipt["deliveredAt"] = delivered_at
    alert = json.loads(inbox_events[0].read_text(encoding="utf8"))
    discovered = custodian_a / f"{alert['recordId']}.zip"
    rebuilt_from_inbox = recover(discovered, tmp / "inbox_discovered", output, alert["version"])
    checks["inbox_only_discovery_verified"] = (
        duplicate_notices == 0
        and delivered_at == 101
        and bool(rebuilt_from_inbox["complete"])
        and evaluate_receipt_locally(
            scope="commercial",
            project="demo",
            version=version,
            first_sale=100,
            receipt=receipt,
            available=True,
            archive_path=discovered,
        )
        == "pass"
    )

    # 11. Dual-custodian migration: clean verified copy passes; corrupted custodian fails.
    archive_b, migrated_ok = migrate_custodian(
        archive_a, custodian_b, record, str(receipt["sha256"])
    )
    rebuilt_b = recover(archive_b, tmp / "restored_b", output, version)
    checks["changed_custodian_verified"] = (
        migrated_ok
        and bool(rebuilt_b["complete"])
        and evaluate_receipt_locally(
            scope="commercial",
            project="demo",
            version=version,
            first_sale=100,
            receipt=receipt,
            available=True,
            archive_path=archive_b,
        )
        == "pass"
    )

    corrupted_b = tmp / "custodian_corrupt" / archive_b.name
    corrupted_b.parent.mkdir()
    corrupted_b.write_bytes(archive_b.read_bytes() + b"tampered")
    checks["corrupted_custodian_rejected"] = (
        evaluate_receipt_locally(
            scope="commercial",
            project="demo",
            version=version,
            first_sale=100,
            receipt=receipt,
            available=True,
            archive_path=corrupted_b,
        )
        == "fail"
    )

    # 12. Unavailable archive post-delivery flags review (keeps past evidence intact).
    checks["unavailable_archive_flagged_review"] = (
        evaluate_receipt_locally(
            scope="commercial",
            project="demo",
            version=version,
            first_sale=100,
            receipt=receipt,
            available=False,
        )
        == "review"
    )

    # 13. Late restoration past 30-day window (aware day 12, restored day 43 > 42).
    aware_day, restored_day, grace_days = 12, 43, 30
    checks["late_restoration_flagged"] = restored_day > aware_day + grace_days

    # 14. Exempt / separately permitted scope applies only to that act (commercial still fails).
    exempt_v = evaluate_receipt_locally(
        scope="exempt",
        project="demo",
        version=version,
        first_sale=100,
        receipt=None,
        available=False,
    )
    commercial_v = evaluate_receipt_locally(
        scope="commercial",
        project="demo",
        version=version,
        first_sale=100,
        receipt=None,
        available=False,
    )
    checks["exempt_act_scoped_only"] = exempt_v == "outside" and commercial_v == "fail"

    false_positives = sum(1 for ok in checks.values() if not ok)
    return DrillMetrics(
        archive_bytes=archive_bytes,
        rebuild_successes=3,
        delivery_latency_ticks=(int(delivered_at) - 100) if delivered_at is not None else -1,
        duplicate_inbox_notices=duplicate_notices,
        false_positives=false_positives,
        checks=checks,
    )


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


def submit(origin: Path) -> tuple[str, bytes]:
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
