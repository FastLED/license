# LegalLean blind implementation

The working directory contains the contestant Model.lean for Q1–29 and supplemental proofs Check.lean and Variants.lean. RC3.md, A.md, B.md and C.md record the independent text review. I read only the assigned contract, coverage, texts and LegalLean sources for policy. No scored cases or keys. No Q30 implementation.

Use Lean 4.29.1 and LegalLean 629d404f. Put the directory containing LegalLean/Core.olean and LegalLean/Defeasible.olean on LEAN_PATH. The setup supplied those objects directly. This run does not test Lake, the entire framework, or its solver. From this directory, with one input JSON array on stdin for the final command, run

```sh
export LEAN_PATH=".:$LEAN_PATH"
lean -o Model.olean Model.lean
lean Check.lean
lean Variants.lean
lean --run Model.lean
```

Observed wall times with shell time were 0.679 s, 0.479 s, 0.332 s, and 0.653 s respectively. The last command used one row per query with a through e all 1, then two zeroes. These single local samples include startup. Check.lean reports only standard Lean axioms for named proofs. Model.lean accepts the protocol's well-formed rows and rejects an unsupported query or wrong length. Invalid fact values are outside the contract.

LegalLean.Core supplies Deontic for actual permission, duty and prohibition verdicts and LegalRule for notice and publication. P2 and P3 proofs relate executable guards to declarative trigger predicates. LegalLean.Defeasible supplies DefeasiblyHolds with a proved trigger, evidence and E1 defeat flag. I wrote the defeat condition and its evaluation. The framework supplies no automatic interpretation here. Ordinary Lean implements completion of unknown inputs, status transitions, deadlines, conflict search, reporting codes, JSON and proof checking. Pilot witnesses include a commercial modified distribution triggering both duties and a private modification with no publication duty. Payment is absent from P1's input domain. T2 treats an outstanding violation without notice as violated.

## L5 proof map

Model.lean enumerates both Boolean choices. The impossible proof rules out each value when both constraints apply. The controls proof constructs choices after dropping either constraint and tests both choices with neither.

|Query|Choice true|Positive requirement|Negative requirement|Corrected witness|
|---|---|---|---|---|
|9|publish|C1|C2|keep C1 alone and publish|
|10|rights remain terminated on day 31|C3|C4|keep C4 alone and restore|
|11|private activity|C5|C6 requires distribution|keep C6 and allow exception for distribution|

For Q11 the abstraction assumes private and distributed are mutually exclusive and either alternative is available for the witness. A conflict concerns inconsistent normative demands in Q9 and incompatible states in Q10. Q11 tests an empty intersection. These are bounded semantic choices, with no general-purpose defect detector.
