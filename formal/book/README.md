# Building the complete RC3 review draft

[Read the instrument](../../generated/LICENSE) · [Trace any paragraph](../../generated/COVERAGE.md)
· [Audit](AUDIT.md) · [Proof scope](PROOFS.md) · [Scenarios](SCENARIOS.md)

The [plain-language guide](../../generated/QUICKSTART.md) and
[offline checklist](../../generated/DECISION.html) share the same
[branch table](guide.py). Download the HTML and open it locally. The compiler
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
uv run python -m formal.generate --preview reciprocity
uv run python -m formal.generate --write
uv run python -m formal.generate --check
uv run pytest -q formal/book
git diff -- generated
```

Preview prints a single clearly marked group to stdout. It may omit other
groups and never writes a candidate. Write and check always require all six
groups, the maintained model, compiled proofs, round trip, negative controls
and inventory comparison. Check is read-only. Linux CI runs it on every PR.
To compare the complete texts, run `git diff --no-index LICENSE generated/LICENSE`.
An empty diff and exit 0 mean all bytes match.

## Editing sources

| JSON Lines production file | Content |
| --- | --- |
| [grants](grants.jsonl) | Front matter, guide and §§1–2 |
| [distribution](distribution.jsonl) | §§3–5 |
| [general](general.jsonl) | §§6–10, including the framed disclaimers |
| [reciprocity](reciprocity.jsonl) | §§11.1–11.3 |
| [supplement](supplement.jsonl) | §§11.4–11.7 |
| [exhibits](exhibits.jsonl) | A, B and complete generic C |

Each production is an ordered triple of permanent unit ID, role and template.
The [grammar](grammar.py) gives typed placeholders for actor, action, modal,
scope, timing, exception, reference and rule. For instance, in §11.3(a)
`{{actor:licensee}}` emits “You” and `{{rule:choice}}` renders the exported
event selection. Keep list order, connective words, indentation, notice text
and punctuation explicit. Fixed language was segmented from RC3 once. The
renderer has no fallback to LICENSE. The test suite assembles it with the
oracle absent. The separate auditor requires the original after assembly.

1. Write a failing case. Change [Rules.lean](Rules.lean) for policy fields,
   their interpretation, wire format and proof. Add the corresponding English
   alternatives to the grammar and distinguishing tests. Fixed text edits
   belong in the appropriate production. Review defined terms in [trace.py](trace.py).
2. Inspect the preview. [The index](index.tsv) records ID, group, role, start
   and end character offsets, SHA-256 of the original UTF-8 span and ordered
   field names. Spans are zero-based and end-exclusive. They include adjacent
   whitespace. Update mappings only with an independently reviewed source
   comparison. Never derive expected results from the candidate under test.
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
