# Clingo blind trial, Q1–29

Use Clingo 5.8.0 on PATH. From this directory, feed the protocol's array of integer rows to `uv run python run.py`. The adapter serializes rows, invokes one solver process and reorders the single answer set. No Python bindings or network services are needed. Input is assumed valid and limited to Clingo integers of magnitude at most 2147483647. Absent T1 distribution means no duty. T2 first violation outstanding without notice means violated (4). A2 considers only the selected channel. All other fact classification and event projection belong to the caller. See rc3.md, A.md, B.md and C.md for the blind textual findings. Altered texts are diagnostic reports only.

Native checks (Clingo normally exits 10 or 30 for satisfiable and 20 for unsatisfiable):

```sh
clingo model.lp pilot.lp 0
clingo model.lp pairs.lp 0
clingo model.lp symbolic.lp 0 --quiet=1
clingo model.lp symbolic.lp 0 -c search=1
echo '[[1,1,0,0,0,0,0,0],[8,0,1,2592001,0,0,0,0],[29,1,0,0,0,0,0,0]]' | time uv run python run.py
```

* Pilot SAT, 1 model with 35 distinct verdicts across all Q1–5 inputs. Constraints require permissions, satisfaction, violation, silence and triggered duties, plus agreement of deadline and existence checks.
* Pairs SAT, 1 model over 12 configurations. For Q9 C1 eliminates publication=0 and C2 eliminates publication=1. Removing C2 permits 1. For Q10 C3 eliminates terminated=0 on day 31 and C4 eliminates terminated=1. Removing C3 permits 0. For Q11 C5 eliminates distribution=1 and C6 eliminates distribution=0. Removing C5 permits 1. Each broken pair has no witness. Each of the nine controls has at least one. See excluded/2 and witness/2.
* Symbolic baseline SAT with 16 models. Counterexample search UNSAT over the same four independent Boolean variables for private use, timely/late outcomes, and decisive unknown education with the school-product override. The fourth bit serves as timeliness for Q3 and school product for Q6. No property compares those two facts.
* First headless run returned [1,8,0] in 0.07 s elapsed, 23892 KiB maximum RSS including uv. Native commands above took 0.005, 0.004, 0.005, 0.006 s respectively in one local run. No failed solver runs or corrective retries. Roughly three minutes for implementation and reports including reading and checks. Installation handled separately. No paid service used by the scripts. Agent billing unavailable.
