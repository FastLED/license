# Charter blind evaluation

Use the supplied Charter binary (reports 1.0.0) and Lean 4.24.0 on PATH. From this directory run

```sh
charter check model.charter
charter test witnesses.charter
charter verify --backend finite --depth 1 pilot.charter
charter verify --backend inductive --depth 1 pilot.charter
echo '[[1,1,0,0,0,0,0,0],[8,0,0,2592000,0,0,0,0],[28,-1,0,0,0,0,0,0]]' | uv run python adapter.py
```

Headless smoke gave [1,8,5] in 0.30 s, 1,000 identical rows took 3.28 s. Python serializes parallel parameter assignments and queries, checks one result per input, and parses Charter JSON. Policy is entirely in model.charter. Ordered slots and codes follow protocol.md Q1–29. No Q30, prose parser, hashed Clause provenance, or legal advice. Values are derived scalars. T1 and T2 compare event timestamps in seconds, with absent first notice treated as an outstanding violation (4). Repeats without written reinstatement terminate. A2 uses survival while hosted and alternate otherwise.

Seven pilot invariants covered initial state plus 5+4+16+8+2+48 independent input choices for Q1–6 (84 states, finite adversarial depth 1, 0.42 s). Native scenarios exercise both triggered and excluded cases (0.22 s). Inductive verification closed all 345 reachable states under repeated pilot acts (41.99 s). These checks concern the encoded domains and properties only. Thresholds on pilot.charter were INCONCLUSIVE because integer variables are coupled. Separate symbolic.charter repeats only P1. Inductive closed six states (0.57 s), thresholds found no counterexample at depth 1 (12 states, 0.16 s). No general symbolic satisfiability claim.

In witnesses.charter positive means publish, remain terminated, or stay private respectively. With both flags true, C1 requires publishing and C2 forbids it. C3 requires continuing termination on day 31 while C4 restores. C5 demands privacy where C6 requires distribution. Each pair excludes both Boolean assignments. Dropping C2, C3 or the privacy condition respectively restores one witness. These are explicit feasibility checks, without automatic discovery of clauses.

Setup retries included a missing directive period (CHR003) and scoping the private invariant to Q2–6 after two L5 control failures. Inductive was repeated after this edit (first run 42.51 s). About four minutes of implementation and review on a prebuilt toolchain. No paid external services used. Model token pricing and installation cost unavailable. See RC3.md, A.md, B.md and C.md for separate manual readings.
