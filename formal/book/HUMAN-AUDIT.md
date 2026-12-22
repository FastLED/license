# Human Blind Comprehension Audit Protocol

> **Purpose:** Establish real-human comprehension evidence for the compiled
> FastLED Reciprocal License, closing the gap noted in [AUDIT.md](AUDIT.md)
> (*"No lawyer or human reader was represented"*). Automation never simulates
> or fabricates a human pass.

## Personas

Run blind sessions across three distinct human reader profiles:

1. **Library Developer (Individual / Maintainer):** modifies Covered Software,
   opens PRs/forks, evaluates private development vs. public sharing.
2. **Commercial Hardware / Firmware Adopter:** ships devices or hosted services
   incorporating Covered Software (both unchanged and modified), manages binary
   source offers, contractors, and GPL combinations.
3. **Open-Source Licensing Counsel:** audits condition vs. covenant framing,
   patent exclusions, reinstatement windows, trademark boundaries, and Exhibit
   notices against MPL-2.0.

## Two-Pass Blind Procedure

1. **Pass 1 (Plain-text instrument only).** Provide only the compiled plain-text
   license (`generated/LICENSE` for RC3 or `generated/rc4-draft/LICENSE` for RC4
   draft) plus the blinded scenario facts below. Do **not** share Lean model
   answers, `SCENARIOS.md`, or `AUDIT.md`.
2. **Pass 2 (With layered reading aids).** Repeat or follow up with
   `generated/READER.html`, `generated/QUICKSTART.md`, and
   `generated/DECISION.html` to measure comprehension lift and navigation time.
3. **Record before reveal.** Capture the reader's verdict, cited section(s),
   time-to-answer (minutes), and confusion/ambiguity notes **before** revealing
   the Lean model predictions in [SCENARIOS.md](SCENARIOS.md).

## Blinded scenarios

### Core scenarios (aligned with `Scenarios.lean` Cases A–H)

- **Case A (Buyer-only source):** Operator modifies v7 and sells a device on Day
  20, giving full source and instructions to buyers only (no public fork/PR/patch).
  *Question:* Do §3.2, §11.3, copyright (§2.1(a)), and patent (§2.1(b)) conditions pass?
- **Case B (Timely fork without alert):** Operator publishes a complete public
  fork with exact base on Day 20 without emailing upstream; compare with and
  without buyer source instructions.
  *Question:* Does §11.3 pass? Does removing buyer instructions fail §3.2?
- **Case C (Intentional withdrawal & restoration):** After Case B, operator makes
  the sole public fork private on Day 21 and reopens it on Day 22.
  *Question:* Does reopening on Day 22 erase the Day 21 breach?
- **Case D (Third-party takedown):** After Case B, an outside host removes the
  sole copy on Day 21; operator learns of it on Day 22 and republishes elsewhere
  on Day 52 vs. Day 53.
  *Question:* Which day is compliant? What if awareness date is unknown?
- **Case E (Act-specific written permission):** Same as Case A, except all
  necessary rightsholders give written permission for *distribution* only.
  *Question:* Are distribution and modification treated identically or separately?
- **Case F (Secondary License election):** After Case A, an eligible recipient
  combines the copy with GPLv3 and elects GPLv3; compare with and without
  initial Exhibit B.
  *Question:* What controls for the recipient's copy, and does election erase the
  original operator's prior breach?
- **Case G (First non-willful breach & cure):** Breach on Day 20, reasonable
  notice from Contributor on Day 21; compare compliance on Day 51 vs. Day 52,
  and compare with no notice through Day 60 vs. Day 61.
  *Question:* When are rights terminated, provisional, ongoing, or uncertain?
- **Case H (Exhibit C & AI agent):** Operator delivers a source location without
  Exhibit C; an AI agent prepares a patch containing an API secret without
  confirmed operator authorization.
  *Question:* Who breached §11.7(a)? Does the agent incur liability by reading?
  What should the agent do?

### Extended multi-clause scenarios (Cases I–L)

- **Case I (Partial merge + fork deletion, §11.3(d)):** Upstream merges 80% of
  the operator's PR; operator then deletes their public fork containing the
  unmerged 20% delta while continuing commercial sales.
  *Question:* Does the partial merge satisfy continuing availability?
- **Case J (Contractor handoff to commercial sale, §11.1 + §11.3(a)):** An
  exclusive contractor receives modified v7 on Day 5 for internal prototyping;
  the company first sells a product containing v7 on Day 30 and publishes source
  on Day 29.
  *Question:* Was Day 5 or Day 30 the first Monetization Event, and is Day 29 timely?
- **Case K (Exhibit B + GPLv3 combination, §3.3 + §11.6 + Exhibit B):** Initial
  Contributor attached Exhibit B. Downstream adopter ships a Larger Work
  combining Covered Software with GPLv3 code under GPLv3 terms.
  *Question:* Is the Secondary License election permitted?
- **Case L (Unchanged library in commercial firmware, §11.2 + §3.2):** Company
  links unmodified Covered Software into proprietary firmware sold in a hardware
  product, keeping its own application code closed while providing source access
  for the Covered Software to buyers.
  *Question:* Must the company publish its proprietary application files or open
  a public fork?

## Scoring rubric

| Metric | Pass threshold | Action on miss |
| --- | --- | --- |
| Core monetization & delivery accuracy (Cases A, B, C, L) | **100%** (0 material misreadings) | File readability defect against affected clause before RC4 freeze |
| Edge-case & cross-clause accuracy (Cases D–K) | **≥ 90%** agreement with Lean model (or explicit recognition of documented `review` ambiguity) | Clarify clause wording or layered reader note |
| Section lookup friction | Reader locates controlling section within ≤ 3 min per case | Improve cross-reference / signpost / guide wording |
| Ambiguity reporting | Every reader-reported tension reconciled against [REVIEW-PACKET.md](../../generated/REVIEW-PACKET.md) | Add to Open Counsel Decision Ledger if legal, or polish prose if editorial |

### Copyable reader worksheet

```markdown
- Reader ID (anonymized): R-01
- Persona: [Library Developer | Commercial Adopter | Open-Source Counsel]
- Artifact(s) tested: [rc3 plain text | rc4-draft plain text | READER.html + DECISION.html]
- Commit SHA: <commit>
- Date: YYYY-MM-DD

| Case | Blind answer | Sections cited | Minutes | Matches Lean? | Friction / ambiguity notes |
| --- | --- | --- | ---: | --- | --- |
| A | | | | | |
| B | | | | | |
| C | | | | | |
| D | | | | | |
| E | | | | | |
| F | | | | | |
| G | | | | | |
| H | | | | | |
| I | | | | | |
| J | | | | | |
| K | | | | | |
| L | | | | | |
```

## Recorded human passes

| Pass | Persona | Artifact | Commit | Result | Status |
| --- | --- | --- | --- | --- | --- |
| — | — | — | — | Awaiting first maintainer-conducted human blind-reading session | **PENDING** |
