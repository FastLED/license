# TLA+ blind candidate

Run from this directory with TLC 2.19 on PATH and a Python 3 standard library.
No network, project dependencies, display, or server required for evaluation.

```sh
tlc -workers 1 Explore
tlc -workers 1 Variants
echo '[[1,1,0,0,0,0,0,0],[8,0,0,2592000,0,0,0,0],[23,1,-1,1,1,0,0,0]]' | uv run python run.py
```

Observed output was [1, 8, 7]. The adapter emits integer literals into an isolated
TLC module and recovers indexed verdicts from PrintT. It validates eight integers
per row, limited to ±2147483647 for this TLC backend. Use the protocol's input
domains. Q30 is reserved. No expected answers or other implementations consulted.
The model uses the supplied seven narrow fragment summaries for Q15–21.

## Evidence and limits

Explore enumerated all 594 input tuples in Cases, computing a verdict then
stuttering. TLC generated 1782 states, 1188 distinct, depth 2, no errors.
This covers all Boolean and declared unknown alternatives, both versions, three
distribution times, four source times including absence, and four notice by
twelve cure times including the exact cutoff and next second. It checks equality
of reachable and expected verdict sets per query, L5 satisfiability, cross-query
duty consistency and independence properties including nonmatching versions,
rejected reports and tool retirement. This is explicit finite exploration. No
symbolic solver or unbounded temporal proof was run. Complete histories are
summarized by the protocol. The numeric inputs encode legally classified facts.
Q8 assumes a known violation (4 without notice) and an elapsed window if notified.
Q13 assumes the alternate is decisive only when the official channel is absent.

L5 uses Boolean model sets, printed for every combination by Explore.

|Clauses|Both active|Corrected control keeping first only|Keeping second only|
|---|---|---|---|
|C1/C2|publication and its negation, no world|publish|withhold|
|C3/C4|both terminated and restored day 31, no world|terminated|restored|
|C5/C6|exception requires private use and distribution, unreachable|private|distributed|

With both clauses disabled both values are reachable. Each conflict or
unreachability follows by exhausting the two possible values of its predicate.

## Effort and headless cost

One implementer, roughly three minutes elapsed from receiving the packet to
writing the report, zero failed trial runs, no paid APIs invoked by the model.
Token and monetary development cost unavailable. First smoke took 1.30 s,
Explore 1.29 s, Variants 1.18 s on the supplied Linux host. A separate batch
of 2000 repeated Q8 rows returned 2000 results in 1.56 s with peak RSS 287076 KiB
for the timed adapter command. These single observations include process startup.
Sources total 164 TLA+ lines, five config lines and 38 Python lines.
