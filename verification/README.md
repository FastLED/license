# Selecting a language for the reciprocal license

[Issue 33](https://github.com/FastLED/license/issues/33) • 2026-12-19 • Engineering evaluation

**Decision implemented.** The project selected plain Lean 4 for the
[maintained specification](../formal/README.md) and Z3 for independent
checks of selected questions. [Issue #35](https://github.com/FastLED/license/issues/35)
introduced the RC3 model. [Issue #37](https://github.com/FastLED/license/issues/37)
added continuing disclosure and a separate experimental receipt rule.

This directory preserves the original comparison, including its Lean candidate.
Use `uv run --script formal/check.py` from the repository root for current model changes.
The scores and replay instructions below describe the historical experiment.

## What the results mean

Each of ten independently written programs matched all 765 scored checks
after correction. Those cover 508 distinct rows. Of 329 hidden rows, 257 overlap
the 436 public grid rows. Report duplicates for replay and count a row once
for scoring. Every reviewer worked from the same abstractions. Neither agreement
nor checked theorems establish that the prose was faithfully formalized.
Keep [attorney review](../LEGAL-REVIEW.md) separate. No operative text,
adoption, permissions to disclose or release tags change here.

### Scorecard

|Rank|Model|Proof /15|Efficiency /7|Ecosystem /5|Total /100|L9 batch s|New proof guard beyond Lean scenarios|
|---|---|---:|---:|---:|---:|---:|---|
|1=|[Lean](models/lean)|15|7|5|100|1.60|Primary|
|1=|[Isabelle/HOL](models/isa)|15|7|5|100|15.82|Direct lemma on grant omission, already caught by tests|
|3|[LegalLean](models/legal)|15|7|3|98|0.74|None, shares Lean kernel|
|4=|[Z3](models/smt)|10|7|5|95|0.12|None|
|4=|[L4](models/l4)|10|7|5|95|2.38|None, Z3 backend|
|4=|[Clingo](models/asp)|10|7|5|95|0.07|None|
|7|[Alloy](models/alloy)|10|4|5|92|0.95|None|
|8=|[Catala](models/catala)|5|7|5|90|0.18|None|
|8=|[Charter](models/charter)|5|7|5|90|3.05|None, Lean foundation|
|8=|[TLA+](models/tla)|5|7|5|90|1.40|None|

The 73 shared points are 20 for corrected accuracy, 15 for the three
witness/control pairs, 10 for six non-equivalent model edits plus three
reviewed text edits, 10 for Q1–30 coverage, 8 for traceability, 5 for
isolated regression-free change and explanation, 5 for replay. All use
query identifiers tied to clauses, named domain predicates, scope notes and
verdict traces through the row ID. Reproducibility covers pinned, working
components with structured output, diagnostics and offline runs after setup.
It excludes the full LegalLean distribution and transitive dependency rebuilds.
Efficiency counts first frozen submissions on Q1–5, Q6–21 and Q22–29, plus
unaided passage. Alloy lost two points for Q8 and one for intervention.
Setup troubleshooting and author edits before freeze are reported separately.
The totals measure this small benchmark, not confidence percentages.

**Tie-break.** Neither leader missed a hidden defect. Use the cost of making,
checking and explaining H1, including one timing run of the full revised
suite because a maintainer must check for regressions. Lean took about
24 + 6 seconds locally, plus 14.06 seconds cumulative replay. Isabelle
took about 13 + 13.36 + 4 seconds locally, plus 134.62 seconds replay.
Even excluding full replay Lean nominally wins by under a second, well
inside timing uncertainty. The rubric did not prescribe clock boundaries.
Isabelle needed no proof repair and changed fewer model lines (15 additions
versus 26 additions and two deletions). Prefer Lean's simpler standalone
replay and dispatcher proofs. Reopen if a larger amendment reverses cost,
a second model uniquely catches a consequential error or a core obligation
cannot be represented without an assumption. Review raw costs in each
model's CHANGE.md, the [proof audit](audit.md) and [independent replay](reproduction.md).
Do not total wall times across concurrent agents. Token data was unavailable.

## Progression and findings

|Level|Cumulative checks|Outcome|
|---|---:|---|
|0|—|[16 candidates and three interchange options](screen.md). Ten working entries.|
|1|5|All distinguished endorsement silence from four permissions.|
|2|35|All passed. Combine P2 and P3 projections into all 32 histories with [pilot.py](pilot.py). Both obligations have positive and negative witnesses.|
|3|119|All passed school precedence and decisive unknowns.|
|4|276|Alloy paused. First disagreement minimized to Q8 first accidental violation, no notice, no cure, no writing. Sixteen rows varied irrelevant inputs. Correct answer 4, a violation already exists. The author chose 2, an outstanding duty. Corrected and reran from L1.|
|5|300|All three opposing pairs detected with controls. No claim of arbitrary discovery in prose.|
|6|456|All passed role, authority, confidentiality, host and corporate cases.|
|7|560|All passed the [seven selected fragments](coverage.md), no whole-license compliance claim.|
|8|715|All passed narrow RC3 queries. See review below.|
|9|765|Fresh implementers added the identical embargo exercise. All earlier vectors preserved against corrected baselines. No score for unsupported claims.|

Initial submissions were frozen through Q29 before scoring, so later stages
could run without feedback. The Q8 failure stopped Alloy's cumulative pass.
The [raw diagnostic batch](results/initial/alloy-raw.json) preserves all
original answers. The [corrected replay](results/corrected/alloy.json) uses
the adjudicated reading. Q13 reviewers differed when a previously accepted
report disappeared. The judge required the material to survive publicly.
See [review scripts](review) and [protocol](protocol.md).

The independent review also found an out-of-domain disagreement with Q7.
Without a distribution, asking whether publication preceded that distribution
has no defined answer. The six-to-four split is in [probe.log](results/independent/probe.log).
The runner now rejects absent Q7 distribution and invalid domains before
starting any model. Model CLIs alone assume valid inputs. This correction
does not change scored facts. Q7 requires an actual distribution at t >= 0.

### RC3 findings

* **Unresolved legal question.** Q22, §§2.7 and 5.1. Patent consequences of
  omitting the mandatory notice require review. Encode uncertainty explicitly.
* **Textual ambiguity.** Q24, §11.2. Keep ordinary preprocessing distinct
  from copying implementation source. The include-only case needs review.
* **Conditional findings.** Q23, Q25 and Q26 apply only after classification
  of materiality, timely publication and a qualifying election. Q27 tests
  mandatory notice carriage. Q28–29 separate guidance, authority and party
  status. Reading alone supplies no publication authority in this model.
* **Seeded defects.** A creates opposing effects under an incompatible
  election. B can change timing for a version with two monetization events.
  C changes retired-tool coverage. All ten implementers identified these by
  reading variants, not automated extraction. The Q25 timely bit alone
  cannot reveal B. [Key and generator](review/secret) and [audit](audit.md)
  distinguish manual detection from executable witnesses.
* **Model errors and limits.** Q8 was a representation mistake. No automatic
  discovery of a contradiction in the unchanged license is established.
  Bounded agreement is exhaustive only over the enumerated grids. Proofs
  cover selected predicates, not mutual equivalence. No proof connects
  raw English, real event classification, adapters and court outcomes.

## Replay from the repository root

Use [setup notes](screen.md) and [frozen plan](plan.md). All tests simulate
disclosure locally. The commands do not contact upstream repositories.

```sh
uv run --frozen pytest -q verification
uv run --offline --no-project python verification/replay.py lean --out /tmp/lean-results
uv run --offline --no-project python verification/pilot.py /tmp/lean-results/lean.json
uv run --offline --no-project python verification/replay.py lean legal isa asp alloy catala tla charter l4 smt --out /tmp/comparison
uv run --offline --no-project python verification/review/generate.py > /tmp/scenarios.json
```

The CLI prints candidate, stage, count, seconds and peak child KiB. Generate
altered texts only in a temporary directory with the pinned LICENSE as the
absolute argument to review/secret/mutate.py. For exact original mutation
replay use an export of 46ae7d66bb8d9e2c84ef436a37c9f506def3c0e8 and run
`uv run --offline --no-project python verification/mutations.py lean` or
substitute any model key. A process failure requires manual proof review,
never automatic detection credit.

* [Initial results](results/initial), [post-change](results/final),
  [independent](results/independent), [native outputs](results/native)
  and [mutation logs](results) are separate. Each model directory contains
  its own assumptions, proof scope and replay notes.
* [Runner tests](test_runner.py) rejected a wrong verdict of 5 on permitted use
  (expected 1) and accepted 1. They also reject malformed output, unsupported
  values, missing answers and timeouts. [Evidence tests](test_evidence.py)
  check the frozen fixture hashes, full vectors and original disagreement.
* Baseline 48068bc froze criteria, e999385 preserved the failed Alloy case,
  46ae7d6 completed L8 and 6517ded added L9. Keep the follow-up implementation
  separate from this experiment.
