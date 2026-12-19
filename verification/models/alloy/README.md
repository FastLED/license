# Alloy 5 batch model

From this directory, set ALLOY_JAR to the absolute alloy5.jar path and put a full JDK 21 on PATH. Tested headless with OpenJDK 21.0.12. No GUI, external SAT executable or network service is needed during evaluation.

```sh
echo '[[1,4,0,0,0,0,0,0]]' | uv run python run.py
echo '[]' | uv run python run.py pilot.als
echo '[]' | uv run python run.py checks.als
uv run python smoke.py
```

The Python adapter transports JSON. Java parses the model once, constructs literal calls and invokes Alloy SimInstance on each concrete row. This path evaluates native expressions without SAT search. The alternate file argument runs the native solver on the selected module's commands, checking each expectation. Use policy.als via the evaluator only. The 2592000 literal would be impractical with SAT enumeration of all Int atoms.

Inputs are valid frozen Q1–29 rows with signed 32-bit integers. Timestamp range is 0 through 2147483647 seconds with -1 for absence. Outside this range parsing fails. Cure compares elapsed seconds to avoid adding 30 days to a large timestamp. For first violations with notice assume the window has elapsed if no timely cure is recorded. Repeats depend only on written reinstatement. Q13 uses complete surviving content when official hosting exists and only the alternate otherwise. Q14 treats a non-subsidiary as the parent. L7 applies only the supplied fragments to classified facts. Separate markdown findings cover L8. Variant analyses are manual blind text comparisons. Q30 is reserved.

## Evidence before corpus scoring

* pilot.als checks all pilot assignments Q1–6, with unknown education compared against both concrete completions. Four signed bits suffice. Pilot UNSAT means no counterexample. Nonvacuous SAT reaches a triggered duty. Five-bit contradiction probes yielded C1C2, C3C4 and C5C6 UNSAT. Both clauses respectively force publication and its absence, day-31 termination and its absence, or private and distributed status. Corrected C1Control SAT drops prohibition (x=1), C3Control SAT drops permanence (x=0), C6Control SAT drops privacy (x=0). Here x is the binary proposition in possible.
* checks.als uses six signed bits. Versions, Cure, Authority and Materiality had no counterexamples. CureWitness was SAT. These are bounded properties over the explicit domains in each assertion. The cure probe substitutes a two-tick window in the same function to make SAT search small. Real 2592000-second boundaries are exercised concretely. No unbounded proof or whole-license verification is claimed.
* Timed local pilot run 1.034 s, symbolic checks 1.347 s, 800-row batch repeating 37 hand-authored smoke cases 0.961 s including Java startup. One process per batch. These are single wall-clock observations. Two development corrections before freeze (SafeList iteration and Alloy formula precedence). Successful checks required no retries. No paid API or install during this step. Token spend, monetary inference cost and independent installation time were unavailable. Roughly five minutes for implementation, checks and findings on pre-provisioned dependencies.
