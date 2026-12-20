# Full RC3 comparison and independent readings

**Decision for #51.** Ready for review as an exact RC3 reproduction. The
[attorney record](../../LEGAL-REVIEW.md) remains pending. The build adds no
policy change, approval, upstream alert requirement or RC4 receipt obligation.

## Comparison in both directions

The [frozen original](https://github.com/FastLED/license/blob/6eceaa2b65dd138b94145e0eee74c25a917acc60/LICENSE)
and [generated instrument](../../generated/LICENSE) both have 820 lines and
44,103 bytes. SHA-256 in both directions is
`c46471504fd976d1e3693506d13b1d8c3bc25dca94c333736cb431b647692d67`.
The complete patch is empty. Each indexed span owns exactly its own rendered
characters. The 171 ordered units cover all characters once, including
nested lists, the informative guide, version choices, project placeholders
and all three notices. There were no added terms, lost qualifications,
changed references, relocated exceptions or glossary differences.

| Part | Units | What received particular attention |
| --- | ---: | --- |
| Front, guide, §§1–2 | 62 | Steward versus grantor, ownership threshold, patent scope, first distribution, fair use |
| §§3–5 | 23 | Recipient delivery, confidentiality, cure, patent litigation exclusions, surviving end-user grants |
| §§6–10 | 15 | Disclaimer frames, liability exceptions, forum, construction, received-version default |
| §§11.1–11.3 | 34 | Exclusions, per-version events, route hierarchy, exact base, continuity and written authority |
| §§11.4–11.7 | 12 | Earlier releases, marks, elections on a specific copy, separate operator and agent roles |
| Exhibits | 25 | A and B fields, complete generic C, publication authority and private material |

The [coverage ledger](../../generated/COVERAGE.md) links the evidence and
literal term occurrences. Cross-references resolve by ID. Reciprocal references
are retained, never recursively expanded. §§1.1/1.4/1.10 describe contributions
and modifications together. §1.4 and Exhibit A describe attachment. §§3.3 and
11.6 link eligibility and election. §§5.1 and 11.3(f) link breach and cure.
§11.7(a) and Exhibit C link inclusion and its subject. These references change
no wording or execution order. The reference to MPL §10.3 is external.

## Blind reader record

Two independent AI readers received the generated file and synthetic facts
only. They returned the following predictions before seeing model answers.
Their agreement is comprehension evidence. No lawyer or human reader was
represented. Compare the [facts and Lean checks](SCENARIOS.md).

| Case | Reader A | Reader B | Comparison |
| --- | --- | --- | --- |
| A | Buyer delivery passes, public return fails | Same | Matches both independent duties |
| B | Fork suffices without alert, missing buyer directions fail | Same | Matches |
| C | Intentional gap breaches, restoration cannot erase it | Same | Matches for sole copy. Both required a qualifying surviving location |
| D | Day 52 timely, 53 late, awareness needed | Same | Matches assuming another qualifying location |
| E | Only authorized distribution exempt, disputed scope unresolved | Same | Matches for monetization-connected modification |
| F | Election displaces conflict for recipient, B blocks, past breach remains | Same | Matches |
| G | Day 51 ongoing, day 52 provisional with longer-term uncertainty | Same | Lean flags longer-term review, see below |
| H | Missing C breaches operator duty, no duty by reading, withhold secret | Same | Matches, separate notice file optional if the full notice is included |

**Limits found.** Neither reader assumed a random surviving mirror or mere
reactivation at the same URL suffices. We clarified C and D to require the
specific qualifying facts in §§11.3(d,e). Escalate ambiguous locations.
Deliberate removal alone does not classify willfulness. Both readers noted
the uncertain effect of earlier notice on the separate 60-day route in G.
The model's review outcome leaves that issue open. Both also flagged the
copyright-only condition in §2.7 versus possible indirect patent consequences
in §5.1. These are inherited scope or interpretation questions. No material
difference in translation remained.

For counsel, also compare the guide's imperative fork instructions with
§11.3(c)'s independent routes and fallback, the trademark reservations in
§§2.3 and 11.5, and Exhibit A's “should identify” with its limits on omission.
Keep the guide informational. The generator preserves these tensions for
review. It cannot establish authority, a real sale, public access, notice,
mixed signatures, intent or enforceability.

## Failure evidence

- Initial implementation tests failed on missing compiler and Lean modules.
  A deliberately permissive buyer-only example failed in Lean.
- An independent code review found that a character could move between two
  adjacent source entries without changing the joined output. It also found
  missing collective exhibit references. Both regressions failed before
  correction. The final checks enforce row ownership, field placement and
  collective references as well as total equality.
- [Tests](test_book.py) reject 30 editorial changes across all sections and
  exhibits, including lost exceptions, scope, modalities, connective words,
  altered references, disclaimers, jurisdiction, timing, privacy and truncation.
  [Lean](Rules.lean) rejects 20 changed fields including two unsupported
  targets. All 50 planted edits were detected. No survivors or equivalent
  controls were counted. Additional structural failures include missing or
  duplicate units, stale digests, reordered text, moved boundaries and
  malformed protocol input. These finite results do not exhaust possible edits.

The shared grammar recovers only the twenty parameters from controlled
English at declared positions. A coordinated change to both a template and
its parser could otherwise agree. The independently frozen source and
per-unit digests catch textual drift. [Thirteen proofs](PROOFS.md) establish
agreement for specific projections. Other provisions rely on maintained
examples, supplied facts and reviewed fixed language. A matching digest
establishes textual identity alone.
