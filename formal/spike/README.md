# Can a reader recover the disclosure deadline?

See the [act-specific permission follow-up](PERMISSION.md) for #47.

**Go for [one exception pilot](https://github.com/FastLED/license/issues/47) only.**
In [#46](https://github.com/FastLED/license/issues/46), both readers recovered
the initial disclosure outcomes. The two variable fields survived translation.
Most of the clause is still fixed text. Full-license generation remains untested.

## Replay from the repository root

The [generated English excerpt](GENERATED.md) is tracked in Git. Run
`uv run python -m formal.spike.check --write` after editing rules or wording.
Review and commit the generated diff with the source changes. The default
replay and Linux CI regenerate in memory and reject a missing or stale file.
The write command runs the proof and test checks before updating the file.

Use [Lean 4.29.1](../README.md#reproduce-from-the-repository-root) on PATH
(or set LEAN to the executable), uv and Python 3.11+. Run
`uv run python -m formal.spike.check`. It builds in temporary storage,
prints proof dependencies, exports all rules, compares two UTF-8 renderings
per rule, parses each, checks the recovered list in Lean, prints the verdicts
and checks mutations. Unexpected differences exit nonzero.

### Experimental, non-operative output

> For each version of Modified Covered Software, You may use, reproduce, modify, or distribute that version in connection with a Monetization Event only if its complete Compliance Source is Publicly Available through a mechanism in Section 11.3(c) on or before the date of the earliest Monetization Event for that version. Determine the date in the time zone of Your principal place of business. Compare calendar dates only, regardless of the order of events within a day.

Both exported and recovered values are `{"choice":"earliest","boundary":"inclusive"}`.
The last sentence makes the model's day resolution explicit. It is an
experimental interpretation. [RC3 §11.3(a)](../../LICENSE#L598-L610) controls.

## What was checked

[Grammar](clause.py) in token order is HEAD, ("on or before" | "before"),
"the date of the", ("earliest" | "latest"), TAIL, end of input. HEAD and
TAIL are the exact fixed spans above ending at "11.3(c)" and beginning at
"Monetization Event for that version." Case and punctuation matter.
Whitespace between tokens can vary. Errors give zero-based character offsets.
The parser receives only text. No model or rule identifier selects an answer.

| Rule component | Source and model |
|---|---|
| Fixed actor, acts, only if | §11.3(a) assumes You need permission for the specified act under ordinary authority. A clear result cannot grant permission. |
| Fixed version, event, local day | §§11.1, 11.3(a) use Release.work, version, RC3.trigger and preclassified calendar days. |
| choice | §11.3(a) uses RC3.firstDay. The counterfactual lastDay takes the maximum. |
| boundary | §11.3(a) uses RC3.timely (≤). The strict counterfactual uses <. |
| Fixed source and route | §§11.3(a–c) use same-version reports and RC3.qualifies, including completeness, public access and route requirements. |

[Spike.agrees](Clause.lean) proves `evaluate base r = RC3.assess r` for every
Release by case analysis. Lean reported no axiom dependencies for this proof.
Spike.exhaustive covers all four rules using standard propext. No admissions
or new axioms. [Main.lean](Main.lean) checks decoded equality and JSON shape
for the finite list. There is no proof of Python, natural language semantics,
the inputs or the counterfactuals against a separate specification. The
renderer and parser share literals. An incorrect shared term could round-trip.
An independent expected string, mutations and readers provide additional checks.

## Results

[Lean examples](Cases.lean) check all 28 cells. C means clear for this
condition, V violation and R review. Forks qualify except where the version differs.

| History | Earliest inclusive (base) | Earliest strict | Latest inclusive | Latest strict |
|---|---|---|---|---|
| Private evaluation | C | C | C | C |
| Sale day 20, no source | V | V | V | V |
| Sale and fork day 20 | C | V | C | V |
| Sale day 20, fork day 21 | V | V | V | V |
| Sale v7 day 20, fork v8 day 19 | V | V | V | V |
| Sales days 1 and 3, fork day 2 | V | V | C | C |
| Paid service, materiality unknown, no source | R | R | R | R |

With a confirmed sale on day 1 and an uncertain service on day 3,
publication on day 2 fails the base rule and requires review under latest
inclusive. Latest uses the full history. With no confirmed event the most
restrictive possible history can consist of just the first uncertain event.

Two independent AI readers saw only the clause, definitions and synthetic
facts before comparison. Each matched all seven base outcomes and the six
edited same-day and two-sale predictions. Private evaluation was inapplicable,
which maps to clear. The first reader found the sentence dense and questioned
access later on the sale day. We added the final sentence. The second reader
accepted a morning sale and evening publication. Both flagged that "latest"
could appear to undo a past failure. These are snapshot results only.
Keep earliest. No human readability study or attorney approval was obtained.

**Red to green.** Initial tests failed on missing clause and Clause imports.
After implementation, substituting min for max in a scratch copy failed both
latest rows and the uncertain-service check. Restoring max passed.
Lean detected both valid wording edits as structural mismatches. The
[11 other edits](test_clause.py) failed parsing, including optionality,
loss of version scope, undefined source, bad reference and trailing exception.
No seeded changes escaped. Whitespace controls passed.

**Cost.** 119 Lean and 173 Python lines including tests and replay.
Strict timing needed one enum alternative, a comparison branch, vocabulary
and parsing changes, and two rows of expectations. Latest additionally
needed a recursive maximum and new uncertain-event bounds. These are
implementation counts, with no isolated timing measurement.

**Limits.** Assume classified authority, facts, complete source, stable
access and local days. No determination of lawful uses independent of the
license, later disappearance or privatization, notification, continuing
availability, remedies, separate permission, recipient elections or RC4
receipts. The [review record](../../LEGAL-REVIEW.md) remains separate.

### Local validation

Linux, uv 0.13.5, Python 3.15.1, Lean 4.29.1, Z3 4.16.0,
BasedPyright 1.40.2, Pyright 1.1.411, Ruff 0.16.4 and pytest 9.1.1.

- `uv run basedpyright formal/spike`, `uv run basedpyright`, `uv run pyright`,
  `uv run ruff check formal/spike` and `uv run ruff check .` passed.
- `uv run pytest -q formal/spike` passed 13. `uv run pytest -q verification tests`
  passed 54 including the 25 default tests.
- `uv run --script formal/check.py` (formerly the removed shell wrapper, now
  PEP 723 Python under the no-bash policy) passed with 29 audited proofs and 32 pilot histories.
  `uv run --offline --no-project python verification/replay.py lean`
  passed nine historical groups. Artifact checksums and lock check passed.
