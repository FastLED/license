# Can written permission escape its scope?

**Decision for [#47](https://github.com/FastLED/license/issues/47) — proceed with
bounded experiments.** With the assessment instruction, the second blind reader
recovered every tested outcome. Without it, a reader cleared a case RC3 sends
to review. Keep procedural instructions visibly separate from draft terms.
A useful next experiment would test mixed direct and delegated grants. This
result does not support generating the entire license or approving adoption.

## Reproduce

Follow the [setup](README.md#replay-from-the-repository-root) and run
`uv run python -m formal.spike.check`. This also runs the original deadline pilot.
[PermissionMain.lean](PermissionMain.lean) exports the policy, decodes the
recovered JSON, checks the complete shape and value against the original and
evaluates the recovered policy. The replay checks two identical UTF-8 renderings.
Both original and recovered values were

```json
{"deadline":{"choice":"earliest","boundary":"inclusive"},"delegated":true}
```

### Experimental, non-operative text

Append the following to the [base disclosure condition](README.md#experimental-non-operative-output).

> Section 11.3 does not apply to a particular act by You for that version if written permission for that act is given by every rightsholder whose permission is necessary for it or by a person or entity authorized to grant that permission. No rightsholder must offer separate permission. Publishing or maintaining this License text alone gives no authority to grant permission.
>
> Assessment instruction. If the authority or scope of a claimed permission is unresolved, refer the act for review even when disclosure was timely.

The first paragraph models [§11.3(g)](../../LICENSE#L675-L679).
The second describes [RC3.applyAuthority](../Reciprocity.lean#L75-L87).
The [parser](permission.py) reads the deadline prefix and consumes the exact
suffix with or without the representative alternative. Only whitespace varies.
Offsets index normalized text. All other exception wording is fixed. Matching
shared vocabulary cannot prove that prose accurately captures legal meaning.

## Results and abstraction

[Executable cases](PermissionCases.lean) use one operator, distribution of
v7, a sale on day 20 with a qualifying fork that day, a sale without disclosure,
or an undisclosed paid service with unknown materiality.

| Evidence for this exact act | RC3 authority | Timely sale | Undisclosed sale | Uncertain service |
|---|---|---|---|---|
| Absent | standard | Clear | Violation | Review |
| Necessary written grant missing, no delegate | standard | Clear | Violation | Review |
| Oral only | standard | Clear | Violation | Review |
| Writing by all necessary holders | writtenByAll | Exempt H | Exempt H | Exempt H |
| Writing by fully authorized representative | writtenByAll | Exempt D | Exempt D | Exempt D |
| Unresolved scope or authority | unresolved | Review U | Review U | Review U |

Exempt H and D both map to clear with distinct holder and delegate reasons.
Review U identifies the authority question. All other outcomes carry the
ordinary reason. A supplied claim summarizes one target. If its applicability
to a queried act is uncertain, supply unknown for that query. A known different
target confers nothing. Release histories must belong to the queried actor.

For undisclosed sales with written authorization only for A distributing v7,
A distributing v7 was exempt H. A modifying v7, B distributing v7 and A
distributing v8 were each violations. Publishing or maintaining the license
alone left an undisclosed sale in violation.

[Five Lean proofs](Permission.lean) cover every modeled release under the fixed
policy. Agreement relates the verdict to RC3.underAuthority after scope
selection. Matching specializes that result to the supplied evidence.
Unrelated gives the ordinary verdict and reason for any unequal scope.
Steward invariance and publication alone show that the stewardship flag
cannot create a grant. Matching and publication alone use standard propext.
The other three have no axiom dependencies. No new axioms or admissions.

## Blind readings

Two fresh AI readers received the generated text and synthetic facts without
the code or expected outcomes. Their predictions were recorded before comparison.
Column order follows the matrix above.

- Reader 1, without the assessment instruction, predicted Clear / Violation /
  Review for the first three rows, all exempt for each written route, and
  **Clear / Review / Review** for unknown scope (17/18). The reader noted
  that a missing signature need not mean a missing written grant. We clarified
  the fact pattern. The model does not authenticate signatures.
- Reader 2, with the instruction, predicted the same first five rows and
  **Review / Review / Review** for unknown scope (18/18). The reader flagged
  mixed grants. Both readers matched all four scope decisions and denied
  automatic grant authority to a maintainer.
- Both saw deletion of the representative alternative. Reader 1 questioned
  whether representative writing could still count as holder writing.
  The edited policy is rejected. Its synthetic delegate-only violation is
  a distinguishing test, with no claim about interpreting that altered draft.

## Falsification and cost

The initial test files failed on missing imports. A scratch implementation
that ignored the scope key then failed all three cross-scope Lean examples.
The final [parser tests](test_permission.py) reject 13 wording edits including
every → any, written → oral, broadened acts, substituted actors or versions,
steward authority and bypassed review. Missing and truncated exceptions fail.
Deleting the delegate route and changing either deadline field parse but fail
Lean equality. **No seeded edits escaped.**

Increment beyond #46 was 145 Lean lines, 106 Python module and test lines
and a net 27 Python replay lines. One additional blind reading was needed.
The 28 Python pilot tests, strict BasedPyright, Ruff, Pyright and 54
verification and repository tests were checked separately from Lean proofs.
The maintained formal suite passed with 29 audited proofs and 32 pilot histories.
All nine historical Lean replay groups passed. Artifact checksums matched.

This experiment assumes evidence classifications. It cannot determine real
ownership, grant validity, mixed signatures, conflicting claims, revocations,
recipient rights, remedies, continuing availability or enforceability.
Refer unresolved authority for review. The [attorney review record](../../LEGAL-REVIEW.md)
remains separate.
