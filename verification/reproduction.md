## Independent replay of 6517ded

A separate reviewer exported commit `6517dedf6e9078cf3c26928d94463264d16aee4d` with `git archive`, checked all five review fixture digests and used the already provisioned Linux toolchains. From that clean source the reviewer ran `uv run --offline --no-project python verification/replay.py lean legal isa asp alloy catala tla charter l4 smt --out /tmp/legal33/review-results`. This checks repeat execution with installed tools. It does not establish clean installation, offline provisioning or independent toolchain provenance. CPU contention from concurrent proof checks makes these single timings illustrative. RSS is the runner's maximum child measurement, not a sum across processes.

| Model | Nine runs total, s | L9 alone, s | Max reported KiB |
|---|---:|---:|---:|
| lean | 14.059 | 1.602 | 659228 |
| asp | 0.515 | 0.067 | 17740 |
| legal | 6.262 | 0.736 | 567180 |
| isa | 134.615 | 15.815 | 1807184 |
| catala | 1.092 | 0.175 | 41424 |
| charter | 13.550 | 3.045 | 101344 |
| tla | 12.048 | 1.395 | 289184 |
| l4 | 10.336 | 2.376 | 108640 |
| alloy | 8.947 | 0.954 | 175520 |
| smt | 0.803 | 0.123 | 32488 |

### Evidence and independent checks

* Each of the 90 stage runs matched the frozen verdicts. All eight earlier result vectors per candidate were unchanged after adding Q30, using the corrected Alloy baseline. The raw initial Alloy output still has 16 mismatches on 15 distinct Q8 rows. Final L9 contains 765 cases but only 508 distinct rows. Of 329 hidden inputs, 257 coincide with the 436 grid inputs. Only 72 expand coverage.
* Independently checked the pilot matrix for all 32 five-bit histories per tool. Also sent each tool 128 explicit duty and status projections with independent preservation and timeliness bits, five action queries and 50 Q7/Q8/Q30 timing probes including zero and the signed 32-bit upper limit. All 183 agreed with separately calculated expectations. This tests a product of projections. The interface cannot express a coupling between preserving notice and timely publication.
* Plain Lean 4.29.1 checked all 20 named theorems in 1.748 s with axiom reporting. The pilot, action, nonvacuity and three pair theorems use no axioms. Others used at most propext, Classical.choice and Quot.sound. LegalLean's Model, Check and Variants took 0.766, 0.941 and 0.335 s with only standard Lean axioms in the named reports. For both models the reviewer added a scratch proof enumerating the 128 five-bit projections through the integer row decoder and checking their codes by kernel reduction. Both checked with only standard axioms. The first scratch proof needed a syntax correction from List do-notation to flatMap. No candidate file changed.
* Z3 4.16.0 took 0.034 s for the symbolic batch. The two pilot disagreement searches were unsatisfiable, both activation controls had witnesses, all three conflicting pairs were unsatisfiable and all three repairs satisfiable. A/B/C yielded unsat, sat with days 0/1/2 and sat with retirement. H1 found no counterexample over its integer domain. The solver's answers are trusted without external proof certificates.
* Isabelle separately reprocessed the theories and smoke batch in 14.413 s with [1,3,5]. Policy imports Main. Bridge additionally assumes CJ axioms, including overlap for aggregation. The external CJ_DDL digest matched. Its exploratory Nitpick command ends in oops and proves no consistency theorem. The batch decision procedure does not derive verdicts from the CJ axioms.
* Repeated Clingo's four native checks (1, 1, 16, 0 models), Alloy pilot and checks (all expected SAT/UNSAT including Embargo), TLC Explore and Variants (1,348 and one distinct states, no errors), Charter witnesses, finite and inductive pilot checks (84 and 345 states), L4 check/prove (16 proved, ten evaluated, embedded Z3 4.15.4) and sweep (600 rows), and Catala's 1,980-row pilot. A sweep showing that every verdict occurs cannot on its own establish per-row accuracy.

### Assumptions and recommendation

An extra unscored row `[7,1,-1,0,-1,0,0,0]` exposed a disagreement. With no distribution event, ASP, Isabelle, SMT and TLA+ return 0. Plain Lean, LegalLean, Catala, Charter, L4 and Alloy return 4. Q7 presupposes a distribution, while the general timestamp convention allows absence. Require a nonnegative distribution at the Q7 input boundary or specify and test the missing-event outcome before using these models interchangeably. None of the scored inputs settles this choice.

Prefer plain Lean for a small trusted specification with proofs through the query dispatcher and explicit verdict types. LegalLean's rule records give useful names, but defeat and status logic remain hand-coded, and its pilot theorems focus on helpers. Keep a separate SMT model if independently formulated constraints, counterexamples and concrete variant witnesses justify duplicate maintenance. It exposes the Q7 precondition and can exercise the variant B date calculation missing from Q25's preclassified timely bit. All three L5 defects are supplied as pairs over a single Boolean choice. They test feasibility after manual formalization. Q13 follows the judge's continued-availability interpretation. Q22 and Q24 review outcomes are explicitly encoded. No replay proves that the text was correctly translated, that all clauses can coexist or that a license is legally enforceable.
