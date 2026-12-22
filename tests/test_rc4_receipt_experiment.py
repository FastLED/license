"""RED -> GREEN adversarial test suite for RC4 disclosure receipts experiment (#38)."""

from __future__ import annotations

import json
from pathlib import Path

from formal.experiments.rc4_receipt import drill

ROOT = Path(__file__).resolve().parent.parent
DISCLOSURE_DOC = ROOT / "formal/experiments/rc4_receipt/disclosure.md"
RECEIPT_LEAN = ROOT / "formal/experiments/rc4_receipt/Receipt.lean"
DISCLOSURE_SMT = ROOT / "formal/experiments/rc4_receipt/disclosure.smt2"
DISCLOSURE_TXT = ROOT / "formal/experiments/rc4_receipt/disclosure.txt"


def test_receipt_experiment_unauthorized_publication_blocked_before_upload(tmp_path: Path) -> None:
    """Negative test: unauthorized payload must be refused before any archive or inbox write."""
    origin = tmp_path / "fork"
    version, _output = drill.submit(origin)
    inbox, backup = tmp_path / "inbox", tmp_path / "backup"
    backup.mkdir()
    queue = tmp_path / "queue.json"
    record = {"project": "demo", "version": version, "recordId": f"demo-{version}"}
    archive = backup / f"{record['recordId']}.zip"

    receipt = drill.enqueue_authorized(
        origin, archive, queue, inbox, record, authorized=False, contains_secrets=False
    )
    assert receipt is None
    assert not archive.exists(), "Unauthorized enqueue must never write an archive"
    assert not queue.exists(), "Unauthorized enqueue must never queue an inbox notice"

    secret_receipt = drill.enqueue_authorized(
        origin, archive, queue, inbox, record, authorized=True, contains_secrets=True
    )
    assert secret_receipt is None
    assert not archive.exists(), "Secret-bearing payload must never be archived"


def test_receipt_experiment_adversarial_matrix_and_dual_custodian_metrics(tmp_path: Path) -> None:
    """Cover falsified/stale receipts, missing delta/deps, custodian migration, and metrics."""
    metrics = drill.run_adversarial_suite(tmp_path)

    # All required #38 adversarial checks executed and passed.
    expected_checks = {
        "falsified_receipt_rejected",
        "stale_receipt_rejected",
        "unavailable_dependencies_rejected",
        "missing_delta_rejected",
        "silent_fork_rejected",
        "late_delivery_rejected",
        "deleted_original_recovered",
        "unavailable_archive_flagged_review",
        "changed_custodian_verified",
        "corrupted_custodian_rejected",
        "queue_exhaustion_escalated_pending",
        "late_restoration_flagged",
        "exempt_act_scoped_only",
        "unauthorized_publication_refused",
        "inbox_only_discovery_verified",
    }
    assert expected_checks <= set(metrics.checks)
    assert all(metrics.checks[name] for name in expected_checks), metrics.checks

    # Observable operational measurements required by #38.
    assert metrics.archive_bytes > 0
    assert metrics.rebuild_successes >= 2
    assert metrics.duplicate_inbox_notices == 0
    assert metrics.false_positives == 0
    assert metrics.delivery_latency_ticks >= 0
    # Verify JSON-serializable metrics report without leaking private customer data.
    encoded = json.dumps(metrics.as_dict())
    assert "customer" not in encoded.lower()


def test_receipt_experiment_contract_lean_theorems_smt_and_recommendation() -> None:
    """Verify #38 operational contract, Lean theorems, Z3 probes, and go/no-go decision."""
    doc = DISCLOSURE_DOC.read_text(encoding="utf8")
    for required_section in (
        "## Operational contract",
        "## Outage fairness rules",
        "## Cost, custody, and sunset analysis",
        "## Engineering recommendation (go / no-go)",
    ):
        assert required_section in doc, f"Missing section {required_section!r} in disclosure.md"
    assert "NO-GO" in doc or "HOLD" in doc

    lean_src = RECEIPT_LEAN.read_text(encoding="utf8")
    for thm in ("unauthorizedFails", "pendingNeverPasses", "exemptOutsideOnly"):
        assert f"theorem {thm}" in lean_src, f"Missing Lean theorem {thm} in Receipt.lean"

    smt_src = DISCLOSURE_SMT.read_text(encoding="utf8")
    txt_src = DISCLOSURE_TXT.read_text(encoding="utf8")
    for probe in (
        "unauthorized-publication",
        "queue-exhaustion-pass",
        "missing-dependencies",
        "custodian-migration-intact",
    ):
        assert probe in smt_src, f"Missing Z3 probe {probe} in disclosure.smt2"
        assert probe in txt_src, f"Missing Z3 expected verdict {probe} in disclosure.txt"
