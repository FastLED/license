# Lean candidate

Use Lean 4.29.1 with its bundled JSON module. No Lake project or network is needed once installed. From this directory, run

```sh
lean Model.lean
lean --run Model.lean < smoke.json > actual.json
diff -u smoke.expected actual.json
```

The first command checks the theorems and definitions. The second checks them again and evaluates the ordered batch on stdin. The smoke expectations are local examples written by the model author before running the batch. They are not independent evidence of accuracy.

The input contract supplies validated facts, roles, versions and integer times. The adapter rejects incorrect row lengths and out-of-range queries. It does not validate individual fact domains. Padding has no semantic effect. For Q8 I treat no notice as an outstanding **violation** (4), since the violation already occurred. For Q13 the survival bit accounts for either acceptance or rejection. For Q20 a nonphysical transfer is outside §6(a). The seven L7 slices use coverage.md only. RC3.md and A.md–C.md are separate observations. The variants are reviewed by hand and do not alter the executable.

Proof boundaries are explicit in Model.lean. The pilot covers all five named actions and every Boolean valuation for the notice and source checks including private cases. The deadline and duty results are tested separately. The L5 common feasibility predicate models compliance with a positive and a negative requirement on the same decision. The noDecision theorem rules out both values when both constraints apply, fixedDecisions supplies witnesses after dropping either or both, and allPairs checks the three diagnoses. Timing lemmas range over arbitrary integer times with the stated notice premise. These results check the formalization, without proving the prose translation, parser, runner, or a complete legal instrument correct.

## Trial log

Host time on 2026-12-19 UTC. First source read 22:06:11, first full headless run 22:09:08 (1.289 s wall), independent check and repeated batch at 22:09:14 in smoke.log. Approximately 3 minutes elapsed to validation, overlapping toolchain setup. Two version checks before the executable was installed failed to locate it. Zero failed Lean elaborations, smoke mismatches or proof retries once available. Q8 no-notice was reconsidered during drafting before any execution. The host did not expose model token billing or monetary cost to this implementer. Installation cost is separate. Run counts refer to this blind attempt only.
