# Isabelle/HOL blind submission, Q1–29

Requires Isabelle2025-2 on PATH, the HOL heap, and LogiKEy CJ_DDL.thy at ../hol/CJ_DDL.thy relative to run.py or supplied via CJ_DDL. Tested with SHA256 e167f6867d3da9bd8020a2eab5737d9e0c3b81771bc58fd572da1cb73696de42. Run from this directory with integer arrays on stdin.

    echo '[[1,1,0,0,0,0,0,0],[3,1,1,1,1,0,0,0],[28,-1,0,0,0,0,0,0]]' | uv run python run.py

Expected [1,3,5]. The adapter stages theories in a fresh temporary directory and calls isabelle process_theories. HOL code_reflect compiles run_row to SML. Python handles serialization and dispatch only. Valid protocol facts assumed. The unsupported query sentinel is -1.

## Evidence and limits

Policy.thy is ordinary HOL. Universal pilot lemmas range over all Boolean combinations without enumeration cutoffs. P1 covers any integer action. P2–P4 characterize violations and private scope. pilot_joint exhibits a compliant performance for every context. pilot_reachable shows both performance outcomes can occur when duties bind, with a noncommercial control. E1 checks decisive uncertainty. T1 verifies version isolation and equality. T2 covers arbitrary notice times and the inclusive endpoint. Missing notice leaves a violation (4). Repeat without writing means termination. A3 reads non-subsidiary as the parent itself. Q15–21 use only the provided fragment classifications. See separate RC3, A, B and C reports for Q22–29. Variant diagnostics are standalone lemmas, not alternate batch modes.

L5 defines conflict operationally as no jointly compliant world. witness_iff proves the two-value search exhaustive. C1/C2 demand publication and nonpublication. Drop C2 and publish. C3/C4 demand terminated and restored at day 31. Drop C4 and remain terminated. C5/C6 require private status within a distribution-only scope. Drop the private constraint and distribute. Non-distribution permits a private witness. Each native lemma checks the defect and a live control.

Bridge.thy imports LogiKEy and proves feasibility from ax_5a and ax_5b, a contrary-duty result linking to jointly, and conditional pilot aggregation via ax_5c assuming an overlap witness. These checks run every batch. No claim that CJ forbids contrary obligations merely from their coexistence. The external file includes its own exploratory Nitpick consistency command. No pilot verdict depends on that experiment. The executable decision procedure is separate from CJ model finding. Theorems check the stated abstractions, without verifying the legal translation, generated runtime, or every dispatcher branch.

## Blind implementation log

Roughly six minutes elapsed including reading and smoke on the supplied installation. No paid external tools or model cost telemetry available. A reflected-function probe succeeded (10.82 s), then standalone HOL passed first build (14.37 s). One shell write was refused due to combining PATH and cleanup, then split. The first integrated run and a verbose diagnostic stalled with automated proof search and were stopped (88.81 s and 48.63 s overlapping). Direct axiom instantiation replaced broad search. Integrated smoke passed in 13.36 s. A batch of Q1–29 with a–e set to 1 and f–g to 0 repeated 100 times took 13.94 s wall, 35.73 s user and 10.94 s system, with 2,900 results and identical repetitions. This checks transport and repeatability only. No answer keys consulted.
