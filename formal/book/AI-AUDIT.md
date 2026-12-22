# Continuous Multi-Agent Adversarial AI Audit Protocol

> **Policy:** No human blind-reading sign-off gate blocks engineering iteration.
> Instead, `FastLED/license` runs repeated **blinded adversarial multi-agent AI
> review rounds** against the compiled artifacts (`generated/rc4-draft/LICENSE`,
> `generated/rc4-draft/QUICKSTART.md`, `generated/COMPILED-LEGALESE.md`, and
> `formal/lang/rc3.flaw`) to expose real loopholes, contradictions, drafting
> traps, and compiler drift, then fixes confirmed bugs with RED → GREEN tests
> and re-attacks until convergence.
>
> Formal legal adoption/promotion remains separately tracked in
> [LEGAL-REVIEW.md](../../LEGAL-REVIEW.md) and `#61`; AI audit passes never
> claim attorney approval or alter pinned RC3 (`LICENSE`).

## Adversarial AI Personas

Every audit round launches **four independent blinded AI agents** that read
**only** the compiled user-facing artifacts (never `AUDIT.md`, `LEGAL-REVIEW.md`,
`SCENARIOS.md`, or Lean proof files):

1. **Hostile Loophole Hunter:** Acts as a cynical commercial actor trying to
   monetize Modified Covered Software while evading §11.3 share-back (50/50 JVs,
   contractors, GPL/LGPL laundering, private dependencies, dark-URL forks,
   force-pushing, EdTech/media carve-outs, timezone arbitrage) and checks
   `.flaw` → `COMPILED-LEGALESE.md` fidelity.
2. **Adversarial OEM Adopter:** Acts as an honest embedded C++/firmware OEM
   (headers, macros, templates, static linking, ODMs, contract manufacturers,
   NDA silicon SDKs, resellers) hunting for unintended compliance traps and
   contradictions between `QUICKSTART.md`, `COMPILED-LEGALESE.md`, and `LICENSE`.
3. **Hostile Litigator Auditor:** Attacks internal contradictions between
   MPL-2.0 §§1–10 and Reciprocal Terms §11/Exhibits A–C, cure/termination
   edge cases, cross-references, and compiler drift.
4. **Blinded Reader Tester:** Delivers cold verdicts on Scenarios A–L citing
   only compiled license sections and audits readability + `.flaw` expressiveness.

## Blinded Scenarios

### Core Scenarios (Cases A–H, aligned with `Scenarios.lean`)

- **Case A (Buyer-only source):** Operator modifies v7, sells device Day 20,
  gives source only to buyers (no public repo).
- **Case B (Timely fork without alert):** Complete public fork with exact base
  Day 20 (no PR); compare with and without buyer instructions (§3.2).
- **Case C (Intentional withdrawal):** Timely fork Day 20, intentionally deleted
  Day 21 (only complete copy).
- **Case D (Third-party takedown):** Outside host deletes fork Day 22; operator
  learns Day 22; compare Day 52 (+30d) vs Day 53 (+31d).
- **Case E (Act-specific written permission):** 2 of 3 Contributors vs
  authorized agent of all 3.
- **Case F (Secondary License election):** Combined with GPLv3 under §3.3,
  recipient elects GPLv3; compare without vs with Exhibit B.
- **Case G (First non-willful breach & cure):** Breach Day 1, notice Day 20/21,
  cure Day 51 vs Day 52; repeat breach behavior.
- **Case H (Exhibit C & AI agent):** Adopter omits Exhibit C; AI agent prepares
  secret-bearing push without operator confirmation.

### Extended Edge-Case Scenarios (Cases I–L)

- **Case I (50.0% / 50.0% JV, §1.14 + §11.1):** Two firms form 50/50 JV without
  sole management power; Company A modifies code and transfers to JV.
- **Case J (C++ `#include` & macro expansion, §11.2):** Proprietary `app.cpp`
  includes Covered Software header and expands public API macro.
- **Case K (Partial merge + fork deletion, §11.3(d)):** Upstream merges half of
  PR and closes PR; operator deletes fork containing unmerged half.
- **Case L (Cross-timezone calendar date, §11.3(a)):** SF HQ (UTC-8) sells in
  Tokyo at 01:00 UTC+9 Mar 2 (= 08:00 UTC-8 Mar 1) and pushes fork 23:00 UTC-8 Mar 1.

## Recorded AI Review Rounds

### Round 1 — Four Blinded Adversarial Personas (Baseline `018606d`)

| Finding | Persona(s) | Severity | Summary | Disposition |
| --- | --- | --- | --- | --- |
| **LIT-5 / OEM-4 / LH-9** | Litigator, OEM, Loophole, Reader | Critical | `formal/lang/legalese.py` (`COMPILED-LEGALESE.md`) had concrete semantic drift vs `LICENSE`: §2.3 dropped "Your modifications"; §5.1 inverted 60-day notice/provisional cure and omitted prospective-only; §5.2 dropped `cross-claims` & widened `Contributor Version`; §5.3 dropped `(excluding distributors and resellers)` and `by Your distributors`; §2.2 used `on or after`; §3.2 dropped timely/notice; §11.3(c) dropped fallback; §11.3(g) added un-drafted `and version`; §11.7 escalated `should` to `must`; misleading "zero prose templates" header. | **Fixed** in `formal/lang/legalese.py`, `formal/lang/test_lang.py`, and `generated/COMPILED-LEGALESE.md` (RED → GREEN). |
| **OEM-4 (Guide)** | OEM Adopter | Critical | `QUICKSTART.md` Step 8 routed non-distributing SaaS/internal adopters (`I do not give anyone a copy`) directly to Step 10, skipping Step 9's Exhibit C (§11.7(a)) duty for §11.3 source-location mechanisms; `rc4-draft` had no edition-matched `QUICKSTART.md` (RC3 line anchors pointed past EOF of `rc4-draft/LICENSE`). | **Fixed** in `formal/book/guide.py`, `formal/generate.py`, `generated/QUICKSTART.md`, and new `generated/rc4-draft/QUICKSTART.md` (RED → GREEN). |
| **OEM-1 / Case J** | OEM, Reader | Critical | `rc4-draft` §11.2 ("textual inclusion, ... macro expansion ... regardless of this Section") trapped ordinary C/C++ `#include`, public API macros, and header templates as §1.10(b) Modifications. | **Fixed in `rc4-draft`** (`formal/book/editions.py` `11.2.boundary`): explicit C/C++ `#include`/macro/inline/template safe harbor while preserving copying/pasting/amalgamation rule. |
| **LIT-4 / OEM-2 / OEM-3** | Litigator, OEM | Critical | `rc4-draft` §11.1 contractor carve-out was one-way (`to a contractor`, trapping paid NRE delivery back to commissioning OEM); "each distinct version or state" trapped superseded private R&D commits. | **Fixed in `rc4-draft`** (`editions.py` `11.1.transfers`, `11.1.modified`): bidirectional engagement carve-out + superseded private intermediate clarification. |
| **LIT-10 / LH-7** | Litigator, Loophole | High | `rc4-draft` §11.1(ii) phrase `"non-educational commercial product"` contradicted the Guide and opened a for-profit EdTech SaaS loophole; Exhibit A clashed `should` vs `may be omitted only when`. | **Fixed in `rc4-draft`** (`editions.py` `11.1(ii)`, `A.selection`): removed `"non-educational"` and aligned Exhibit A wording. |
| **LIT-7 / OEM-7** | Litigator, OEM | High | `rc4-draft` §11.7(a) had a broken indentation line and risked forfeiting copyright on valid delta PRs / unified-diff patch reports (§11.3(c)(i),(iii)) or printed box URL pointers (§3.2(a)). | **Fixed in `rc4-draft`** (`editions.py` `11.7(a)`): fixed indentation and added delta-PR/patch-report & printed-URL-pointer clarification. |
| **LIT-8 / OEM-9 / Case K / LH-5** | Litigator, OEM, Reader, Loophole | High | Accidental/unintentional self-outages fell into a dead zone between §11.3(d) and §11.3(e); force-pushing published history was unaddressed; partial-merge closed-PR wording created friction. | **Fixed in `rc4-draft`** (`editions.py` `11.3(d)`, `11.3(e)`): prohibits history-rewrite erasure, clarifies preserved closed PRs, and covers accidental outages under the 30-day restoration window. |
| **LIT-6 / LIT-9 / LH-8** | Litigator, Loophole | Medium-High | §2.3 trademark carve-out omitted §11.5; §11.3(a) principal-place-of-business lacked individual/multi-entity/UTC fallback. | **Fixed in `rc4-draft`** (`editions.py` `2.3.marks`, `11.3(a)`). |
| **LIT-1 / OEM-5 / LH-6** | Litigator, OEM, Loophole | Policy Tradeoff | §2.7 (copyright-only track for §§11.3/11.7(a)) vs §5.1 ("terminate automatically if You fail to comply with any of its terms"). | **Tracked policy decision** in [REVIEW-PACKET.md](../../generated/REVIEW-PACKET.md) §3 (`AUDIT.md` / `LEGAL-REVIEW.md` #3). |
| **LIT-2 / LH-3** | Litigator, Loophole | Policy Tradeoff | §5.1's `"If You were already compliant when notice arrived"` sentence makes the 60-day notice window mathematically vacuous (both notice and silence yield ongoing reinstatement), and Day-31+ late cure lacks explicit termination text. | **Tracked P0 policy bug** in `#30` and [REVIEW-PACKET.md](../../generated/REVIEW-PACKET.md) §3. |
| **LIT-3 / LH-1** | Litigator, Loophole | Policy Tradeoff | Default-on Secondary License (GPLv2/GPLv3/LGPLv2.1) compatibility allows stripping §11.3 via §3.3 + §11.6 unless Exhibit B is attached, and §11.6 waives conflicts for recipients only (not combiners). | **Tracked policy decision** in [REVIEW-PACKET.md](../../generated/REVIEW-PACKET.md) §3 (`LEGAL-REVIEW.md` #4). |
| **LH-2 / Case I / LH-4 / LH-5 / LH-6** | Loophole, Reader | Policy Tradeoff | 50.0% JV deadlock (`>50%` vs `>=50%`), hollow-shell proprietary inverse dependencies, dark-URL fork discoverability, and copyright-condition vs contractual-covenant nexus for pre-compiled SaaS binaries. | **Tracked policy decisions** in `#31`, `#38`, and [REVIEW-PACKET.md](../../generated/REVIEW-PACKET.md) §3. |

### Round 2 — Post-Fix Blinded Adversarial Verification

A fresh blinded Round 2 adversarial verifier reviewed the updated
`generated/rc4-draft/LICENSE`, `generated/rc4-draft/QUICKSTART.md`,
`generated/COMPILED-LEGALESE.md`, and `formal/lang/rc3.flaw` (without reading
`AI-AUDIT.md`, `AUDIT.md`, or Lean files):

- **Verified fixed from Round 1:** All 12 `rc4-draft/QUICKSTART.md` line anchors
  exact; SaaS/internal Exhibit C (§11.7(a)) path closed; `§11.2` C++ `#include`/macro/template
  safe harbor in `rc4-draft/LICENSE`; `§11.1(ii)` EdTech commercial loophole closed;
  `§11.7(a)` delta-PR/patch/box-URL clarity & indent fixed; `§11.3(d,e)` history-rewrite
  & accidental outage covered; `§2.3` vs `§11.5` trademark alignment verified; `§5.1`,
  `§5.2`, `§5.3`, `§11.7` modals fixed in `COMPILED-LEGALESE.md`.
- **New concrete bugs caught in Round 2 and fixed immediately:**

| Finding | Severity | Summary | Disposition |
| --- | --- | --- | --- |
| **R2-1 (`legalese.py` §2.3)** | High | Double-negative wording (`No patent license is granted ... excluding combinations ... or excluding claims`) inverted meaning. | **Fixed** in `formal/lang/legalese.py` + `formal/lang/test_lang.py` + regenerated `COMPILED-LEGALESE.md`. |
| **R2-2 (`legalese.py` §§3.2, 3.4, 11.7)** | Medium | §11.7 omitted non-distributing §11.3 source-repository publishers; §3.4 pointer wording was ambiguous; §3.2 needed `provided that`. | **Fixed** in `formal/lang/legalese.py` + `formal/lang/test_lang.py` + regenerated `COMPILED-LEGALESE.md`. |
| **R2-3 (`guide.py` RC4 drift)** | High | `rc4-draft/QUICKSTART.md` Step 1 still carried stale RC3 `"textual inclusion and macro expansion can count"` contradicting `rc4-draft` §11.2, and Step 7 omitted accidental outage / written notice / history rewrite. | **Fixed** in `formal/book/guide.py` (edition-aware RC3 vs RC4 wording) + regenerated `generated/rc4-draft/QUICKSTART.md`. |
| **R2-4 (`rc4-draft` §11.1 transfers)** | High | Bidirectional contractor wording still spoke only of `"A transfer"` from the OEM's `"You"` viewpoint, leaving a contractor/ODM's NRE fees exposed under §11.1(b–d). | **Fixed in `rc4-draft`** (`editions.py` `11.1.transfers`): symmetric safe harbor for both commissioning party and exclusive contractor across development, testing, manufacturing, delivery, and consideration for that engagement. |
| **R2-5 (`rc4-draft` §2.7 vs §5.1)** | Policy Tradeoff | Independently re-confirmed §5.1's blanket termination clashes with §2.7's copyright-only track. | **Tracked policy decision** in [REVIEW-PACKET.md](../../generated/REVIEW-PACKET.md) §3 (`LEGAL-REVIEW.md` #3). |

## Historical RC3 Baseline Comparison (Consolidated from Former `AUDIT.md`)

The original RC3 full-document reproduction check (`#51`, commit
[`6eceaa2b65dd138b94145e0eee74c25a917acc60`](https://github.com/FastLED/license/blob/6eceaa2b65dd138b94145e0eee74c25a917acc60/LICENSE))
verified byte-for-byte identity across all 171 units (820 lines, 44,103 bytes,
SHA-256 `c46471504fd976d1e3693506d13b1d8c3bc25dca94c333736cb431b647692d67`) and
ran two initial blind AI readers across Cases A–H. Both readers matched the
Lean model across A–H and flagged the §2.7 vs §5.1 patent-termination tension,
§5.1 late-cure uncertainty, §2.3 vs §11.5 trademark scope, and Exhibit A
omission wording — all now tracked in [REVIEW-PACKET.md](../../generated/REVIEW-PACKET.md) §3
and expanded through the continuous multi-agent rounds above.
