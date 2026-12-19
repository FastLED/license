# Catala blind trial, Q1–29

The executable represents the original only. See [RC3](RC3.md), [A](A.md), [B](B.md) and [C](C.md) for independent text review. The variants were compared by reading their diffs against the supplied original, without running a seeded variant model. Nothing here assesses the entire license. Q15–21 use coverage.md's stipulated readings, without external retrieval.

## Repeat locally

From this directory with Catala 1.3.2 and uv on PATH, run

```sh
catala typecheck --no-stdlib --check-invariants model.catala_en
uv run --no-project python pilot.py
echo '[[7,2,20,10,-1,0,0,0],[9,1,1,0,0,0,0,0],[10,1,1,0,0,0,0,0],[11,1,1,0,0,0,0,0],[23,1,1,1,1,0,0,0]]' | env -u DISPLAY uv run --no-project python run.py
```

The headless smoke returned [4,6,6,10,2] in 0.101 s. Empty input array returns []. The adapter maps keys and converts Catala's integer strings. Policy runs in one native Catala interpreter process per batch. Typecheck and structural invariants passed with expected unused reserved f/g warnings. One setup retry after the default compiler looked for an absent Clerk library, resolved via --no-stdlib. No extra Python dependencies, services, or hardware. No API fee or token data available. Initial model and pilot through smoke took approximately 132 s elapsed excluding installation and report writing. Each invocation is well below 120 s on the tested inputs.

## Evidence and limits

The pilot passed 1,926 rows in 0.330 s. It checks exact reachable verdict sets for each question and prints counts. All combinations of the declared finite categories are covered. Timestamps use the finite grid in pilot.py including absent, zero, earlier, equal, the inclusive limit and one second later. This is support coverage, with stronger relational checks for the pilot and selected downstream cases, not an independent oracle for every output. No verdict tuning after a failed pilot. The installation lacks a proof command. The following are hand reductions, not machine proofs.

* P2 applies exactly on distribution. Both preserved and absent notices have one triggered row each. P3's conjunction of distribution, commerce and modification has exactly one triggering Boolean triple, yielding one timely and one late row. Private cases all return 0. E1 leaves four triggering rows among 48 and one decisive unknown. The pilot checks both education completions against the unknown branch.
* T1 projects only the selected source timestamp s. For any nonnegative distribution t the accepted interval is [0,t]. Other-version changes leave both bounds unchanged. T2 first violations with notice n >= 0 reduce to 0 <= cure - n <= 2592000. A missing cure lies below this interval. No notice leaves an existing violation (4) with no clock running. Repeats use written reinstatement alone. This is the synthetic rule, distinct from RC3 §5.1.
* L5 uses native existential search in Decision over both states of each subject. For (1,1), C1 requires published true while C2 requires false (Q9 conflict 6). At day 31 C3 requires restored false while C4 requires true (Q10 conflict 6). C5 needs a private witness and thus distributed false, C6 requires distributed true (Q11 unreachable 10). Each pair has no satisfying valuation. Dropping the second requirement (1,0) admits published, unrestored or private respectively. Dropping the first (0,1) admits unpublished, restored or distributed respectively. The pilot verifies all six corrected controls and all three empty controls return live 11.
* A1 keeps the operator trigger independent of authorization and sensitivity, with 12 triggered rows. A2 ignores rejection status when material survives and tests only alternate publication when the official channel is absent. A3 treats a non-subsidiary as the parent itself.
