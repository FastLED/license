# Can the project recover a release after the fork disappears?

**Decision for [#37](https://github.com/FastLED/license/issues/37). Proceed to a
review draft of the receipt rule. Hold adoption and deployment.** The local
drill demonstrates discovery and recovery without a maintainer vote. RC3
still permits a qualifying fork without a separate upstream alert. Its
[§11.3(d)](../../../LICENSE) addresses loss of public access. The pilot changes
the proposed evidence required at first monetization. It does not change RC3.

## Replay

From the repository root with [the pinned tools](../../README.md#reproduce-from-the-repository-root)
plus Git, run the whole offline check with one command.

```sh
uv run --script formal/cli.py verify
```

For individual results, feed one JSON object to the supported entry point.

```sh
uv run --script formal/cli.py query < formal/tests/withdrawn.json
uv run --script formal/cli.py query < formal/tests/history.json
uv run --script formal/cli.py query < formal/experiments/rc4_receipt/receipt.json
```

| Fixture | Before at e80151a | After |
| --- | --- | --- |
| [withdrawn](../../tests/withdrawn.json) | Exit 0, clear despite extra withdrawal fields | Exit 2, unexpected fields. The initial check rejects history evidence. |
| [history](../../tests/history.json) | Unsupported | Exit 1. Version 7 first sold on day 20, initial clear, sole copy intentionally lost on day 21, continuity violation. |
| [receipt](receipt.json) | Unsupported | Exit 0. Project and version match, deposit timely, delivery confirmed, archive available. |

A validator error says nothing about a breach. The history query accepts the
facts needed to answer that question. A healthy current copy cannot erase
an earlier failure. Contributor-specific notice and reinstatement under
[§5.1](../../Remedies.lean) are separate.

## What changes between the models?

Assume ordinary authority, a commercialized modified version, and all other
requirements met. The two sides answer different questions. RC3 assesses
history. The receipt pilot evaluates one act against its deposit evidence.

| Scenario | RC3 | Experimental receipt |
| --- | --- | --- |
| Timely complete public fork, no submission record | Initial clear | Fail |
| Full timely official PR preserved independently and delivered | Clear | Pass |
| Closed PR still retaining everything | Clear | Pass if receipt retained |
| Partial merge, operator removes sole unmerged delta | Continuity violation | Incomplete deposit fails. Later loss after a valid deposit calls for review. |
| Receipt one second after sale on same local day | Date test clears | Fail |
| First copy appears the next day | Violation | Fail |
| Day 30 of known outside interference | Grace, if supported | Inaccessible material after confirmed delivery gives review |
| Day 31 with no restoration | Violation | Receipt alone cannot decide culpability |
| Timely qualifying alternate, official route unavailable, notice queued | Fallback may clear | Pending until confirmed |
| Another version's disclosure | Violation | Fail |
| Activity classified as exempt or separately permitted | Assess scope and §11.3(g) independently | Outside for that act only |

### History inputs

[History.lean](../../History.lean) reuses the [RC3 trigger and deadline](../../Reciprocity.lean).
Supply one operator per request, all relevant events and reports, per-version
work classifications and an inclusive local calendar day asOf. Supply a fixed
upstreamUsable classification. Identify every distinct state with a different
version ID. Omit no events. Each version referenced without classification
gets a review row. Set inventoryComplete or evidenceComplete false for gaps.
A known violation takes precedence over review. The checker cannot discover
an unreported sale or verify the inventory independently.

Record losses across **all** copies in order. A retained copy must independently
preserve the entire version, including the unmerged remainder. Set retained
to null for uncertain access and cause to unknown for uncertain attribution.
A failed fetch alone supplies no evidence of intent. Only enter restored for
a verified recovery of the same material after an outage. An overlapping
incident cannot restart the clock. Future events, inconsistent recovery dates
and duplicate classifications are input errors.

For outsideControl, give the day of awareness or use null with unaware false
for missing evidence. This requires review for an applicable outage of the
only complete copy. A surviving complete copy satisfies continuity. Set unaware true
only with positive evidence for the whole period. The 30-day clock starts at
awareness and includes day 30. Inspect available and grace even if the RC3
verdict is clear. A timely blocked first attempt is assessed separately via
[blocked](../../Reciprocity.lean), never inferred from absence of a report.
No automatic conclusions about elections, separate permissions or remedies
are drawn by the history query.

### Receipt inputs

[Receipt.lean](Receipt.lean) takes one classified act. The only scope values
are `commercial`, `exempt` and `permitted`. Use commercial for any
covered first monetization, including consideration without a physical sale.
Use exempt or permitted only for reviewed exceptions or authority for that
particular act. Names, version digest and record ID are visible ASCII machine
identifiers. Use a single trusted time scale for firstSale, acceptedAt,
deliveredAt and asOf. Use seconds or finer in practice. The pilot tests
ordering, not timestamp authenticity.

One public record must bind a project, version, authorized payload, build
information and complete source or a reconstructable delta with exact retained
base. Evidence includes dependencies. A link or digest cannot substitute for
retained bytes. Full source needs no delta base. The deposit field records
acceptance independently of delivery and present availability. Ordinary
delivery must reach the designated project inbox by the first event. No
human read or merge is required. For backup, failed means documented inability
to deliver through official intake and queued means durable enqueue by the
deadline. Both are required even after recovery. The queue flag is a
supplied fact. The model has no separate enqueue timestamp. Only an observed receipt of
delivery supplies deliveredAt. A queued item can never pass by waiting.
The model trusts these input classifications. It cannot authorize an agent,
authenticate an archive, or establish a legally enforceable duty.

## Evidence and limits

* **Discovery and recovery.** [The local drill](drill.py) generates two Git
  trees, takes the source offline, rebuilds from the independent ZIP and
  compares both tree identity and program output. Relabeling the base as the
  submitted version fails. Loss of the independent archive after delivery
  leaves the receipt intact and changes the verdict to review.
* **Outage fairness.** At tick 100 both destinations down fails. Backup
  success with a documented primary outage gives pending. Retry at ticks
  101, 102 and 103. A lost acknowledgment at 101 and another outage at 102
  resolve to a single inbox event dated 101. Three failures escalate for
  human review with no further automatic retries. Exhaustion remains pending
  until actual confirmation. These synthetic retry ticks are independent of
  RC3's 30-day clock.
* **False positives.** [History checks](../../tests/Histories.lean) exercise
  incomplete inventories, possible triggers and preserved material. The
  [receipt checks](Receipts.lean) distinguish unconfirmed delivery,
  missing authorization, stale IDs, unavailable archives and acts outside scope.
  Negative controls remove notification, timing, retention and version checks
  individually. Each altered rule must fail Lean.
* **Independent check.** [Z3 probes](disclosure.smt2) isolate a
  single version, fixed event and known materiality. Compare the [expected
  results](disclosure.txt). SAT gives a possible witness under the
  stated assumptions. UNSAT only excludes that combination. This is a
  cross-check of disputed conditions, not full model equivalence.
* **Cost and sunset.** One archive per distinct project/version, one inbox
  event per record and a bounded retry queue introduce real storage and
  monitoring costs. The synthetic drill measures neither production scale
  nor independent administrative control. It simulates public access with
  local files. No automatic sunset is assumed. Do not promise perpetual
  availability or impose indefinite vendor hosting on this evidence.
  Before adoption define custody, migration, retention, funding, clock
  authority, redaction, fallback escalation and project shutdown. Require
  independent operational tests and [attorney review](../../../LEGAL-REVIEW.md).

## Operational contract

To evaluate a mandatory disclosure receipt for #38 without altering pinned RC3,
every receipt record must satisfy eight bounded invariants verified in
[Receipt.lean](Receipt.lean), [drill.py](drill.py), and
[test_rc4_receipt_experiment.py](../../../tests/test_rc4_receipt_experiment.py):

1. **Project & release identity:** Visible-ASCII opaque `project`, reconstructed
   tree `version` digest, and unique `recordId` bound together via SHA-256 over
   the canonical metadata + archive bytes (`compute_receipt_digest`).
2. **Clock authority:** Single monotonic UTC time scale (`firstSale`,
   `acceptedAt`, `deliveredAt`, `asOf`); ordinary acceptance and delivery must
   occur on or before `firstSale`. Production adoption would require an
   independently verifiable RFC 3161 / Transparency Log timestamp authority.
3. **Complete source or exact-base delta:** Either full reconstructed Compliance
   Source (`fullSource`) or an exact verified base plus complete delta
   (`exactBase`), together with build scripts and dependency metadata
   (`buildInfo`, `complete`). A mutable URL or hash alone never suffices.
4. **Independent archive custody:** Stored at an independently retrievable
   location outside the operator's sole mutable fork; verified migration between
   two independent storage locations preserves the commitment digest
   (`migrate_custodian`), while tampered bytes fail closed.
5. **Operator authorization & confidentiality guard:** `enqueue_authorized`
   refuses any payload with `authorized=False` or `contains_secrets=True` before
   creating any archive or queue entry; Lean proves `Pilot.unauthorizedFails`.
6. **Idempotent inbox deduplication:** Delivery uses exclusive record-ID creation
   (`recordId`), so lost acknowledgments and retries collapse to one inbox event
   (`duplicate_inbox_notices == 0`).
7. **Inbox-only discovery:** An upstream project with access only to its inbox
   and the referenced independent archive deterministically reconstructs the
   exact tree and build output without needing access to the operator's fork.
8. **Scoped exemptions:** `scope = exempt | permitted` returns `outside` for
   that act only (`Pilot.exemptOutsideOnly`); commercial acts remain gated.

## Outage fairness rules

- **Documented official intake failure:** Backup enqueue is valid only when
  official intake failure is recorded (`failed = true`) and a durable retry
  record is queued on or before `firstSale` (`queued = true`).
- **No maintainer veto:** Delivery to the project inbox satisfies receipt
  delivery without requiring human review, merge, or approval.
- **Bounded retries & no silent pass:** Retries run up to three attempts; queue
  exhaustion escalates for review and stays `pending` (`Pilot.pendingNeverPasses`).
- **Post-delivery archive loss:** If an independent archive becomes unavailable
  after confirmed delivery, past deposit/delivery evidence stays intact and the
  verdict transitions to `review` rather than silently passing or fabricating
  intentional withdrawal.
- **Restoration window:** Outage restoration past the 30-day awareness clock
  (e.g., aware day 12, restored day 43) is flagged outside the grace window
  (cross-checked in [disclosure.smt2](disclosure.smt2)).

## Cost, custody, and sunset analysis

| Dimension | Offline drill observation | Production gap for arbitrary adopters |
|---|---|---|
| Storage & bandwidth | ~1 KB per synthetic ZIP; 0 duplicate inbox events | Arbitrary adopters ship multi-GB firmware/SDK trees; perpetual mirror funding is undefined. |
| Independent custody | 2 local storage dirs + verified SHA-256 migration | Requires neutral third-party archive (e.g., Software Heritage / Zenodo / escrow) with SLA, DMCA takedown handling, and custody transfer on shutdown. |
| Clock authority | Synthetic integer ticks (`firstSale`, `acceptedAt`, `deliveredAt`) | Requires trusted timestamping (RFC 3161 / Rekor) to prevent backdated receipts. |
| Inbox operation | Local exclusive-create directory; latency 1 tick | Requires a durable public intake endpoint per adopting project plus spam/DoS defense. |
| Sunset / project closure | Manual custody handoff | If an upstream project closes its inbox or archive custodian shuts down, an indefinite receipt mandate would trap honest adopters. |

## Engineering recommendation (go / no-go)

**Decision for [#38](https://github.com/FastLED/license/issues/38): HOLD / NO-GO
as a mandatory RC4 license condition; retain as an optional safe-harbor tooling
specification.**

1. **Why NO-GO for a mandatory condition:** The offline Lean proofs, 43 Z3 SMT
   probes, and adversarial dual-custodian drill confirm the *state machine* is
   sound—but making authenticated third-party archive receipts a *mandatory
   copyright-license condition* for any adopting project is currently infeasible
   without solving neutral archive funding, RFC 3161 clock authority, DoS-safe
   project inboxes, and custodian-sunset transfer. Imposing an unbuildable
   custody requirement would risk invalidating compliance for honest adopters.
2. **What RC4 adopts instead:** Keep discoverable public forks, public PRs, and
   public patch reports (`§11.3(c)`, strengthened in `rc4-draft` against dark
   URLs and history rewrites) as valid compliant routes.
3. **Corrective work required before reconsidering mandatory receipts:**
   (a) integrate a neutral public archive backend (such as Software Heritage
   Deposit) with cryptographic SWHID/RFC 3161 timestamps, (b) define a bounded
   retention/sunset period and custodian-failure fallback, and (c) obtain formal
   attorney review via [LEGAL-REVIEW.md](../../../LEGAL-REVIEW.md).
