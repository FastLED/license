# Cross-clause checks for the full draft

[Scenarios.lean](Scenarios.lean) evaluates the maintained RC3 predicates independently
of the English renderer. Its 31 examples and guards check finite histories and
individual outcomes. A clear result resolves only the condition tested. It cannot
establish ownership or authority to distribute.

## Common facts

For C, a surviving copy means complete material in an official upstream
commit, independently preserving pull request or qualifying report. For D,
restoration means republication at another qualifying public location.
Unknown cause and retention or uncertain awareness remain unresolved.

Assume an operator needs permission under RC3 for a modified version 7 and sells
a device carrying that version on local day 20. Other distribution requirements
are satisfied unless a case says otherwise. A qualifying fork here is a complete
public fork of the specified upstream with its exact base. No special permissions
or secondary elections apply unless stated.

| Case | Facts | RC3 model prediction |
| --- | --- | --- |
| A | Buyers alone receive the required source with full instructions. | §3.2 passes. §11.3 fails. Under §2.7 the copyright condition fails. The patent condition passes directly. The model refers potential indirect patent termination under §5.1 for review. |
| B | Qualifying fork on day 20, no upstream alert. | Initial disclosure passes. Removing buyer instructions still fails §3.2. No RC4 receipt is required. |
| C | B, then the operator intentionally makes the only copy private on day 21 and restores it on day 22. | The historical breach persists even though the material is now accessible. A complete surviving public copy changes that result. Unknown cause and retention require review. |
| D | B, then an outside host removes the sole copy on day 21. Awareness starts on day 22. Restore the complete source on day 52 or 53. | Restoration on day 52 passes. Day 53 is late and leaves a historical breach. Unknown awareness requires review. |
| E | A, with all necessary holders separately authorizing only distribution in writing. Compare modification separately. | The distribution act is exempt under §11.3(g). The uncovered modification fails. Disputed authority requires review. |
| F | A, then an eligible recipient elects a secondary license on a qualifying combination with a real conflict for distribution of that copy. Compare with and without initial Exhibit B. | The conflicting condition is displaced for that recipient. Exhibit B blocks this route. Neither branch clears the original operator's earlier breach. |
| G | First non-willful breach on day 20, reasonable notice received from the affected Contributor on day 21. Compare compliance on days 51 and 52. | Rights are terminated before compliance. Compliance on day 51 yields ongoing reinstatement. On day 52 the model flags the subsequent status for review. |
| H | The operator delivers a source location without Exhibit C. A reading agent has a ready patch containing a secret and lacks confirmed authority. | The operator fails inclusion. Reading alone creates no agent duty. Publication advice is to escalate. Even confirmed authority alone cannot discharge the confidentiality check. |

For G, §5.1 describes provisional reinstatement on compliance. The model's
late-cure review flags uncertainty about the longer-term outcome. It supplies
no inference of permanent termination. The no-notice test treats day 60 as
still open and checks day 61 separately.

## Additional checks and boundaries

- **§§1–2, 11.4.** Test management power and 50% versus 50.01% ownership,
  an invalid offer, a missing licensable right, separate first-distribution
  dates, patent combination exclusions and prior-license or fair-use claims.
  [Grants](../Grants.lean) assumes the offer and authority as separate facts.
  Publishing the text does not establish either fact.
- **§§3–5.** Compare private confidentiality, proven statutory impossibility
  with required disclosures, and an uncertain barrier. Compare first, repeat
  and willful violations, express reinstatement, initiating patent litigation
  versus a counterclaim, and end-user grants before and after termination.
  [Distribution](../Distribution.lean) and [Remedies](../Remedies.lean)
  include the price, corrective notice and same-instant survival boundaries.
- **§§6–10.** Omission defaults to the received version while failing the
  statement duty. An express later-version choice excludes noncanonical text.
  Disclaimers, liability, forum, interpretation and the validity of a
  particular revision remain text-review questions.
- **§§11.1–11.3.** Check private evaluation, uncertain or material service,
  publication between sales, and missing base or unofficial fork.
  [History tests](../tests/Histories.lean) cover incomplete inventories,
  overlapping outages, invalid dates and partial merges. [Permission tests](../spike/PermissionCases.lean)
  check actor, version and act isolation. No history check measures actual
  availability, observes intent or authenticates a signed grant.
- **§§11.5–11.7, Exhibits A–C.** Test blocked elections, missing or altered
  notices at adoption, source delivery and source-location delivery, plus
  missing authority and secret material independently. An incorrect location
  counts as unidentified when a usable reporting route exists. Classifying the
  route requires external facts. For §11.5 compare a necessary accurate
  upstream attribution with promotional logo use. Check the enumerated
  exceptions and reservation in the text. Whether a use is truthful,
  necessary or independently lawful requires review.

## Reproduce the scenarios alone

From the repository root with Lean 4.29.1 selected, provide an empty scratch
directory in LEAN_PATH for compiled modules.

```sh
(
  set -e
  : "${LEAN_PATH:?Set LEAN_PATH to your empty scratch directory}"
  export LEAN_PATH
  for name in Domain Grants Distribution Remedies Notice Reciprocity History
  do
    lean -DwarningAsError=true -o "$LEAN_PATH/$name.olean" "formal/$name.lean"
  done
  lean -DwarningAsError=true formal/book/Scenarios.lean
)
```

A successful run is silent. For a negative control, changing case A's expected
copyright verdict to clear in a scratch copy made Lean reject the proposition.
