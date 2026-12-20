# What happens when a private FastLED fix ships?

See the [continuing disclosure audit and experimental RC4 pilot](disclosure.md)
for the fork loss drill, decision table and engineering recommendation.

Assume an applicable, valid offer under draft RC3, a seller who controls the
change and needs copyright permission, and no exception or outside interference.
The seller modifies version 7 privately. On day 20 they sell a device containing
it. Even if buyers get the source privately and every other distribution
condition is met, **no qualifying public disclosure by day 20 fails §11.3**.

[Commercial.lean](tests/Commercial.lean) checks this transition.
[Rules.lean](tests/Rules.lean) isolates it from §3.2. In
[Reciprocity.lean](Reciprocity.lean), Lean proves `privateSaleFails` for
every natural version ID and sale day, and `lateAloneFails` for every sole
late report. A second sale cannot move the first deadline. The harness also
compiles a [deliberately false claim](tests/FalseClaim.lean.in) in isolation
and requires Lean to reject it with this specific diagnostic.

```text
Tactic `decide` proved that the proposition
  RC3.assess sold = RC3.Verdict.clear
is false
```

Two safeguards prevent overreach.

1. **Share-back without a PR.** A complete, publicly accessible fork of the
   designated upstream with exact base on day 20 passes. A qualifying patch
   also works. A PR-only policy would change §11.3(c).
2. **No unauthorized upload.** Unknown or denied approval or confidential
   contents require escalation even when a patch is ready. Exhibit C guidance
   cannot give an agent authority. The operator remains responsible for the
   release decision and notice carriage.

These results are engineering checks of [a pinned draft](manifest.json).
They establish neither adoption by FastLED nor enforceability. Earlier grants
remain outside this decision. See [clause coverage and assumptions](coverage.md)
and the existing [attorney review gate](../LEGAL-REVIEW.md).

## Reproduce from the repository root

Provide uv with Python 3.11+, Lean 4.29.1 and Z3 4.16.0 on PATH. The toolchain
pin lives under formal/. With elan, set ELAN_TOOLCHAIN to the contents of
formal/lean-toolchain if the root selects another version. LEAN and Z3 may
also name executables. No mathlib or package download is required.

```sh
bash formal/check.sh
uv run --offline --no-project python verification/replay.py lean
uv run pytest -q verification tests
bash formal/check.sh --query < formal/tests/sale.json
```

The last command reports a violation for version 7 at initial disclosure and exits 1.
The first three should exit 0. The supported JSON entry point is check.sh.
It rejects duplicate keys before Lean decodes a single object. Use exact
fields only. Unknown fields, even in nested records, fail validation.
Malformed input, tool failure, timeout (TIMEOUT seconds per process, default
60) or unsupported queries produce JSON errors and exit 2. A review or
pending status or non-eligible advice exits 3. Clear, pass, outside or eligible
exits 0. A violation or failed receipt exits 1. Inspect the scope and verdict
as well as the exit code. No command uploads.

* **release** checks only §11.3(a–c) under standard authority. See
  [sale.json](tests/sale.json) and [Domain.lean](Domain.lean). Supply every
  field, including arrays, booleans and nullable materiality. Use local
  calendar day numbers and distinct natural version IDs. Each list must be
  chronological. Include all relevant events for one operator. A report
  has version, day, route (pullRequest, fork, patch, alternate), publicAccess,
  complete, official, exactBase and described. Booleans are classified facts,
  not repository inspection. Keep upstream usability fixed for this query.
  Use the Lean functions for elections, exemptions by permission, interference,
  continuity, distribution and remedies. A clear result only answers this query.
* **history** checks initial and continuing RC3 disclosure across the supplied
  operator inventory. See [history.json](tests/history.json).
* **receipt** tests one experimental RC4 deposit. See
  [receipt.json](tests/receipt.json). This has no effect on the RC3 result.
* **publish** takes authorized (boolean or null), confidential and ready
  (booleans). Advice is escalate, prepare or eligible. No real authority
  check, prompt or enforcement occurs here.
* **distribution** replays synthetic Q7 only. Supply version 1 or 2, day
  and source1/source2 (natural days or null for no publication). The separate
  [benchmark](../verification/README.md) retains its own hypothetical cure
  and embargo fixtures. They never enter the RC3 decision.

## Evidence for [#35](https://github.com/FastLED/license/issues/35)

* Before implementing the interface, unauthorized publication and missing Q7
  distribution had no executable answer. The original Q7 disagreement is in
  [the benchmark audit](../verification/reproduction.md). The new interface
  requires escalation and a structured input error respectively. Missing tools
  and a 1 ms timeout were also exercised with LEAN and TIMEOUT overrides.
* Before domain modules, Lean rejected the commercial imports and the
  grants, distribution and remedies cases referenced undefined rules. The
  baseline Q25 proof still compiled after dropping the timely conjunct.
  The unchanged runner caught row 649, [25,1,1,1,1,0,0,0], expected 4,
  got 3. Removing the date comparison now breaks the late-report proof itself.
* The harness rebuilds in a temporary module path with warnings fatal.
  24 named theorems and 142 examples compiled. It checks named dependencies
  against propext, Classical.choice and Quot.sound and screens model modules
  for admissions, added axioms and native_decide. Trust includes Lean's kernel,
  toolchain, input classifications and the translation. The 32 pilot histories
  replay four independent projections each against the preserved Lean baseline.
  Full cumulative replay reached 765 rows. Repository tests passed 54/54.
* Ten temporary source edits each had to fail proof checking. Six change
  conjunction, mandatory notice, inclusive deadline, exemption, authorization
  or patent outcome. The others remove the Q25 timing test or implement
  [variants A/B/C](../verification/review/secret/key.md). Witnesses include
  the conflicting election, sales on days 1 and 3 with a day 2 fork, and a
  retired material tool. No license text is mutated.
* [Independent Z3 review](review/review.md) derived 21 probes from the
  prose (11 satisfiable, 10 unsatisfiable). See [witnesses](review/witnesses.txt).
  The two unresolved readings return review in Rules.lean. Neither probe
  establishes equivalence of the full models. A separate engineering reviewer
  replayed a clean snapshot and identified inconsistent awareness dates and
  duplicate JSON authorization. Both were reproduced and given regressions.
  A full local check took about 19 seconds on the development host.

For an incorrect model change, revert the model commit, restore the last
reviewed pins and replay the unchanged benchmark. Reconcile any new text
with the matrix and counsel before updating hashes. No adoption, tag,
approval record or operative text changes are part of this work.
