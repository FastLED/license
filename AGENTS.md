# Working in FastLED/license

This repository contains a reusable draft license, its Lean model, example
header tooling and preliminary research. Start with [README.md](README.md).
These instructions govern work here. Adopting projects need the separate
[Exhibit C notice](LICENSE-AI-AGENT-INSTRUCTIONS.md). This file is the single
agent instruction entry point (no symlinks).

## Choose the source for the task

| Task | Read and edit |
| --- | --- |
| Explain the current draft | [LICENSE](LICENSE) controls. Check [clause coverage](generated/COVERAGE.md) for model assumptions and exclusions. |
| Change or test RC3 logic | [formal/README.md](formal/README.md), [Domain](formal/Domain.lean), [Main](formal/Main.lean) and the relevant clause module. Put cases in [formal/tests](formal/tests/). |
| Audit an operator's versions or an outage | [History](formal/History.lean) replays the supplied inventory. [Reciprocity](formal/Reciprocity.lean) defines trigger dates and disclosure routes. |
| Experiment with delivery receipts | [Receipt](formal/experiments/rc4_receipt/Receipt.lean), [offline drill](formal/experiments/rc4_receipt/drill.py) and [decision table](formal/experiments/rc4_receipt/disclosure.md). RC4 is experimental. Keep RC3 controls intact. |
| Reproduce the language selection | Archived at git tag `archive/language-bakeoff-2026` (see [PROVENANCE.md](PROVENANCE.md#formal-methods-language-bakeoff-archive)). Implement current rules in `formal/`. |
| Work on adopter headers | [Policy](header-policy.toml), [schema](header-policy.schema.json), [tool](tools/license_headers.py) and [tests](tests/test_license_headers.py). |
| Research a legal question | Follow the research workflow below before using external sources or filing an issue. |

## Change a model without changing the question

1. Identify the draft clause, actor, version, relevant time and facts the
   caller supplies. Distinguish a missing fact from a proven exception.
   Record unresolved readings as review or document a prose-only limit.
2. Reproduce the failure with a focused Lean example or CLI fixture before
   changing logic. Include the opposite case and any decisive boundary.
   Preserve the original expected outcomes for refactors.
3. Keep decisions in Lean. **No-bash policy:** zero `.sh` scripts and zero
   `bash` invocations are permitted in maintained tooling or CI. Every Lean
   engine script must be a self-contained PEP 723 (`# /// script`) Python
   entrypoint executed with `uv run --script`. The supported release-gate entry
   point is `uv run --script formal/check.py`. Use its `--query` mode for one
   JSON request. The Python adapter rejects duplicate keys and runs the checks.
   Maintain strict decoding, the scope of each reply, exit codes and the
   [coverage map](generated/COVERAGE.md).
4. Keep proofs free of admissions and new axioms. If a refactor changes a
   mutation target, demonstrate that the intended bad rule still fails a
   proof or test. Use [independent Z3 probes](formal/review/) for disputed
   cases. Document the bounds of any comparison.

A `release` verdict covers initial disclosure for one version only. Use
`history` for continuing availability. Report past failures even after
restoration. A `receipt` verdict answers only the pilot question. The
`distribution` query is synthetic Q7. The `publish` query gives advice
and cannot grant publication authority. Use synthetic data in the drill.

## Verify from the repository root

[Hosted CI](.github/workflows/test.yml) runs these checks on Linux, Windows
and macOS. [Project settings](pyproject.toml) limit default pytest discovery
to `tests/`. Pyright and BasedPyright cover `tools/`, `tests/`,
`formal/book/`, `formal/lang/`, and the PEP 723 runner scripts under `formal/`.

```sh
uv run pytest
uv run ruff check .
uv run pyright
```

Linux CI runs `uv run --script formal/ci_lean.py` (which invokes the unified
PEP 723 CLI `uv run --script formal/cli.py` for `compile --check` and
`generate --edition all --check`, plus `basedpyright` and `pytest`).
Use `uv run --script formal/cli.py` for all formal operations (`compile`,
`explain`, `generate`, `diff`, `query`, `verify`). Commit generated files with
their sources. Keep the pinned draft independent.

For formal changes, run the following check explicitly after following the
[tool setup](formal/README.md#reproduce-from-the-repository-root). It runs the
maintained model, 29 named proof audits, 32 pilot histories, negative controls,
offline drill, and 39 Z3 SMT probes.

```sh
uv run --script formal/check.py
```

For documentation changes, run the affected examples, check local links and
compare actual output and exit status with the guide. Report what was run,
what was skipped and any remaining assumptions. A proof establishes a
property of a model under its inputs. It cannot verify a real sale, ownership,
authority, adoption or enforceability.

## Preserve draft and release boundaries

- [LEGAL-REVIEW.md](LEGAL-REVIEW.md) records pending attorney review. Never
  infer approval from passing tests, a quoted example, a header-tool result
  or an AI review. `tools/license_headers.py` rejects non-`-rc` stamping
  unless `LEGAL-REVIEW.md` records an unambiguous header `Status: APPROVED`
  with reviewer, date, and reviewed commit. Follow the review record before
  recommending adoption, tagging v1.0.0 or stamping the final identifier.
- Preserve published versions and the original [MPL](MPL-2.0.txt). Only
  draft terms when explicitly requested. Material revisions need a new
  candidate identifier and [provenance](PROVENANCE.md). Keep proposals apart
  from the pinned RC3 inputs. Do not change existing software grants.
- [ARTIFACTS.sha256](ARTIFACTS.sha256) checks distributed files including
  the header tool. [formal/manifest.json](formal/manifest.json) pins the
  model's license, generic notice and policy. For an authorized revision,
  review the source changes, notice templates, identifiers, Exhibit C copy,
  policy digest and cross-references together. Refresh only affected pins
  after review. Never refresh hashes merely to silence a failure.
- Header profiles are examples. Check the actual target roots and exclusions
  before inventory. Preview writes with `--dry-run`. Both `update` and
  `apply` modify eligible files. Preserve separately licensed material.

## Authority, notices and research

The text steward publishes and versions the license. That role alone conveys
no software ownership, separate-permission authority, beneficiary status or
standing to enforce. Identify the applicable Contributors and rightsholders
for a particular adoption or enforcement question. Separate permission needs
written authorization from all necessary holders or their authorized
representative. Do not infer an obligation to offer it. Investigate FastLED
software history or headers only when the question specifically concerns
that software's adoption, rights or enforcement.

Section 11.7(a) requires the complete generic Exhibit C at adoption and with
the specified source deliveries and source-location mechanisms. Keep that
human or entity obligation separate from agent guidance. Reading alone does
not make an agent a contracting party or enforcement target. Confirm operator
authority before public disclosure. Escalate uncertainty and keep secrets,
personal data and unrelated files out of submissions.

For interpretation, statutes, cases, infringement, remedies, litigation,
enforcement or legal strategy, read [the research instructions](docs/research/AGENTS.md)
in full and check [the index](docs/research/INDEX.md) before searching
the web or opening an issue. Use the indexed matter memo as the canonical
record. Follow the local routing, source, cross-link and verification rules.
Keep research separate from drafting. Obtain authorization before external
actions such as publishing findings, filing issues or contacting counsel.
