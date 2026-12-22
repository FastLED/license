# Checking the draft with Lean 4

The maintained model separates three questions about the same change.

- **Was it public on time?** [Reciprocity.lean](Reciprocity.lean) computes the
  first qualifying calendar day per version under draft RC3. A complete
  qualifying public fork can meet this rule without a PR.
- **Did the source stay available?** [History.lean](History.lean) replays an
  operator's supplied inventory. An intentional withdrawal can violate §11.3(d)
  even when initial disclosure succeeded.
- **Would the proposed receipt rule pass?** [Receipt.lean](experiments/rc4_receipt/Receipt.lean) models
  a separate RC4 experiment. The [decision table](experiments/rc4_receipt/disclosure.md) explains
  what changes if the project needs a durable copy and a delivery record.

The [source manifest](manifest.json) pins the inputs. The [clause map](../generated/COVERAGE.md)
explains the assumptions and limits. Lean checks the implications of encoded
rules and supplied facts. It does not discover sales, establish ownership,
authorize publication or decide enforceability. [Attorney review](../LEGAL-REVIEW.md)
remains pending.

## Reproduce from the repository root

Use `uv`, Python 3.11 or newer and **Lean 4.29.1**. No bash is required: every
Lean engine runner uses PEP 723 inline script metadata and executes via
`uv run --script`. Install prerequisites first. With elan and the pinned
toolchain already installed, select it from the repository root by setting
`ELAN_TOOLCHAIN` to the value in `formal/lean-toolchain`.

The full check also needs Git with `git init -b` support and Z3
(tested with 4.16.0). The harness accepts `LEAN` and `Z3` executable paths.
The separate benchmark uses `lean` on PATH. No mathlib is needed.

```sh
uv run --script formal/check.py
```

Expect exit 0. The runner rebuilds in a temporary directory, audits the
named proof dependencies, checks the query interface, exercises an offline
loss drill and expects deliberately altered rules to fail. A line such as
`rejected notification` means the suite caught the planted mistake.

### Compile and check a Lean 4 scenario file

To translate a concrete scenario into Lean 4 code and compile it directly
against the license contract modules (`Domain`, `Reciprocity`, `Grants`,
`Distribution`, `Notice`, `History`, `Remedies`):

```sh
uv run --script formal/cli.py check-scenario formal/examples/CommonScenarios.lean
uv run --script formal/cli.py check-scenario formal/examples/FalseComplianceClaim.lean --expect-fail
```

`check-scenario` rejects `sorry`, `admit`, `axiom`, and `native_decide`,
caches compiled `.olean` contract modules, and returns exit `0` only when
Lean 4 proves every scenario theorem (or exit `1` when Lean refutes a false
compliance claim).

### Ask one question

Use `uv run --script formal/check.py --query` with a single JSON object on stdin.
This mode needs no Git or Z3. For example, run the following command by
itself. Exit 1 is intentional.

```sh
uv run --script formal/check.py --query < formal/tests/history.json
```

For version 7 the input records a qualifying fork on the sale date and
intentional loss of the sole complete copy a day later. Read the **scope**,
the overall verdict and the version details together.

| Query | Returned scope | Example and expected outcome |
| --- | --- | --- |
| `release` | `rc3.initial_disclosure` | [sale.json](tests/sale.json) gives `violation` (1) for one version sold without disclosure. |
| `history` | `rc3.history` | [history.json](tests/history.json) gives `initial=clear`, `continuity=violation`, `available=false` (1). |
| `receipt` | `rc4.pilot` | [receipt.json](experiments/rc4_receipt/receipt.json) gives `pass` (0) with a timely deposit, confirmed delivery and present access. |
| `publish` | `rc3.publication_advice` | Unclear permission gives `escalate` (3). No upload occurs. |
| `distribution` | `benchmark.Q7` | A matching publication on the distribution day gives `clear` (0). This is a synthetic timing exercise. |

Use these examples independently. The first intentionally exits 3.

```sh
echo '{"query":"publish","authorized":null,"confidential":false,"ready":true}' | uv run --script formal/check.py --query
echo '{"query":"distribution","version":1,"day":20,"source1":20,"source2":null}' | uv run --script formal/check.py --query
```

| Exit | Meaning |
| --- | --- |
| 0 | `clear`, `pass`, `outside` or `eligible` for the selected question. Check for grace periods and excluded acts. |
| 1 | `violation` or `fail` in that model. |
| 2 | Invalid input or execution error. No compliance conclusion. |
| 3 | `review`, `pending`, `prepare` or `escalate`. Further evidence or action is needed. |

[Domain.lean](Domain.lean) and [Main.lean](Main.lean) define the supported
inputs. Include every field, even nullable ones. The wrapper rejects duplicate
keys. Strict decoding rejects unknown keys at any depth. For example,
[withdrawn.json](tests/withdrawn.json) supplies history fields to the initial
query and returns `unexpected_fields` (2). Use a history for continuing duties.
Lean returns JSON on stdout. Wrapper errors such as malformed JSON or
duplicate keys go to stderr. `TIMEOUT` defaults to 60 seconds per subprocess
in [check.py](check.py). The [drill](experiments/rc4_receipt/drill.py) uses separate 10-second limits.

For RC3 supply ordered events and reports for one operator, natural day
numbers in the principal business time zone and a distinct version ID per
state. Keep upstream usability fixed. See [history and receipt inputs](experiments/rc4_receipt/disclosure.md)
for incomplete evidence, restoration and fallback. Review grant, election,
permission and reinstatement questions separately using the [clause map](../generated/COVERAGE.md).

## Evidence and maintenance

At [9238768](https://github.com/FastLED/license/tree/9238768d642b10c365f6afdcfa90b26cfacd62b1/formal)
the maintained suite contained 29 named proofs, 179 Lean examples and
37 history guards. The proof audit checks named dependencies against
`propext`, `Classical.choice` and `Quot.sound`. It also screens module
source for admissions, extra axioms and `native_decide`.

- [Commercial.lean](tests/Commercial.lean) and [Rules.lean](tests/Rules.lean)
  separate the buyer's access from public disclosure. The harness requires
  Lean to reject [the opposite claim](tests/FalseClaim.lean.in) for the
  expected reason. [Notice.lean](Notice.lean) separates notice carriage
  from an agent's authority to disclose.
- [Histories.lean](tests/Histories.lean) and [Receipts.lean](experiments/rc4_receipt/Receipts.lean)
  exercise continuing availability and the proposal independently.
  The 14 mutations include removal of the notification, retention, timing
  and version checks. Removing the deadline comparison breaks the
  `lateAloneFails` proof.
- The [RC3 review](review/review.md) has 21 Z3 probes. The [additional
  probes](experiments/rc4_receipt/disclosure.smt2) add 18. These compare bounded cases under
  stated assumptions. They do not prove equivalence of the complete models.
- The harness also replays 32 synthetic pilot histories via [Pilot.lean](tests/Pilot.lean).
  The historical 10-language benchmark (`verification/`) is archived at git tag
  `archive/language-bakeoff-2026` (see
  [PROVENANCE.md](../PROVENANCE.md#formal-methods-language-bakeoff-archive)).

[Hosted CI](../.github/workflows/test.yml) runs default pytest, Ruff and
Pyright. Run the formal suite explicitly. Keep [the model pins](manifest.json)
and the historical benchmark stable during refactors. For a faulty model
change, revert that change, restore the prior reviewed pins and replay the
checks. Follow [the repository guide](../AGENTS.md) for authorized revisions.
