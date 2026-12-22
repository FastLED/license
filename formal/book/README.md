# Building the complete RC3 review draft

[Read the instrument](../../LICENSE) · [Trace any paragraph](../../generated/COVERAGE.md)
· [AI Audit](AI-AUDIT.md) · [Proof scope](PROOFS.md) · [Scenarios](SCENARIOS.md)

The [plain-language guide](../../generated/QUICKSTART.md) and
[offline checklist (GitHub Pages)](https://fastled.github.io/license/DECISION.html) share the same
[branch table](guide.py). Static HTML (`index.html`, `READER.html`, `DECISION.html`)
can be built locally with `uv run --script formal/build_pages.py --output _site`. The compiler
checks the RC3 field values before rendering both views. Review their wording
and paths whenever the policy changes. These reading aids are separate from
the proofs and cannot certify compliance.

This is an experimental reproduction of the pinned draft. The publication
decision stays with the [review process](../../LEGAL-REVIEW.md). Keep the
original [license](../../LICENSE), grants, release pins and notices intact.

## From the repository root

Use [Lean 4.29.1](../README.md#reproduce-from-the-repository-root), Python
3.11+ and uv. After `uv sync --locked`, the build needs no network or LLM.
Select Lean on PATH or supply its executable with LEAN.

```sh
uv run --script formal/generate.py --preview reciprocity
uv run --script formal/generate.py --write
uv run --script formal/generate.py --check
uv run --script formal/generate.py --edition all --write
uv run --script formal/generate.py --edition all --check
uv run --script formal/generate.py --diff rc3 rc4-draft
uv run pytest -q formal/book
git diff -- generated
```

Preview prints a single clearly marked group to stdout. It may omit other
groups and never writes a candidate. Write and check always require all six
groups, the maintained model, compiled proofs, round trip, negative controls
and inventory comparison. Check is read-only and verifies byte-for-byte RC3
identity against root `LICENSE` in memory. Linux CI runs it on every PR.

## Editing sources

| Multiline clause source | Content |
| --- | --- |
| [grants](clauses/grants.md) | Front matter, guide and §§1–2 |
| [distribution](clauses/distribution.md) | §§3–5 |
| [general](clauses/general.md) | §§6–10, including the framed disclaimers |
| [reciprocity](clauses/reciprocity.md) | §§11.1–11.3 |
| [supplement](clauses/supplement.md) | §§11.4–11.7 |
| [exhibits](clauses/exhibits.md) | A, B and complete generic C |

Each clause begins with a Markdown heading `## [<id>] <role>` (with optional
`line` or `inline` join mode; default is a blank-line paragraph break). The
[grammar](grammar.py) gives typed placeholders for actor, action, modal,
scope, timing, exception, reference and rule, with zero embedded layout
whitespace. Legacy RC3 line-wrapping quirks live strictly in [layout.py](layout.py).
For instance, in §11.3(a) `{{actor:licensee}}` emits “You” and `{{rule:choice}}`
renders the exported event selection. Fixed language was segmented from RC3 once.
The renderer has no fallback to LICENSE. The test suite assembles it with the
oracle absent. The separate auditor requires the original after assembly.

1. Write a failing case. Change [Rules.lean](Rules.lean) for policy fields,
   their interpretation, wire format and proof. Add the corresponding English
   alternatives to the grammar and distinguishing tests. Fixed text edits
   belong in the appropriate clause file under `clauses/`. Review defined terms
   in [trace.py](trace.py).
2. Inspect the preview. [inventory.tsv](inventory.tsv) records semantic unit
   ID, group, role and ordered rule field names (zero hardcoded byte offsets).
   Spans and line ranges are computed dynamically by `compute_spans`.
   [rc3_golden.tsv](rc3_golden.tsv) pins per-unit RC3 SHA-256 digests solely
   for backwards-compatibility auditing. Never derive expected results from the
   candidate under test.
3. RC3 requires byte identity. An intentional policy or wording change must
   use a separately authorized edition with a distinct identifier, reviewed
   source spans, [provenance](../../PROVENANCE.md) and regression evidence.
   Preserve this edition. The RC4 receipt experiment is outside this build.
4. Run the commands above, review all generated diffs, run the full gates in
   [AGENTS.md](../../AGENTS.md) and commit outputs with their sources.
   Preserve the original ASCII logo's trailing padding on lines 2–28.
5. To roll back, revert the change on a feature branch as a unit, including
   its source, tests, index and outputs. Run write and check again. Confirm
   all output hashes against the last accepted commit before submitting the revert.
   Never overwrite a published grant or recycle a release identifier.
