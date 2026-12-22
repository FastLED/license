# FastLED Reciprocal License — Attorney Review Packet

> **STATUS: PENDING ATTORNEY REVIEW.** This compiled packet is an engineering and paralegal navigation aid. It **does not constitute legal advice or attorney approval**, does not modify [LEGAL-REVIEW.md](../LEGAL-REVIEW.md), and does not authorize promotion ([#61](https://github.com/FastLED/license/issues/61)) or final identifier stamping ([#44](https://github.com/FastLED/license/issues/44)).

- **Frozen RC3 candidate:** [LICENSE](../LICENSE) (SHA-256 `c46471504fd976d1e3693506d13b1d8c3bc25dca94c333736cb431b647692d67`)
- **Next-edition readability candidate:** [generated/rc4-draft/LICENSE](rc4-draft/LICENSE) ([diff from RC3](rc4-draft/DIFF-FROM-RC3.md) · [readability metrics](rc4-draft/READABILITY.md))
- **Interactive & layered aids:** [Layered Reader (Pages)](https://fastled.github.io/license/READER.html) · [Quickstart](QUICKSTART.md) · [Interactive Checklist (Pages)](https://fastled.github.io/license/DECISION.html) · [Adversarial AI Audit Protocol](../formal/book/AI-AUDIT.md)

## 1. Section-aligned redline from MPL-2.0

Comparison between unmodified [MPL-2.0.txt](../MPL-2.0.txt) (under MPL §10.3), frozen `rc3`, and readability-polished `rc4-draft`.

| Section | MPL-2.0 → RC3 | RC3 → `rc4-draft` | Status |
| --- | --- | --- | --- |
| Section 1 — Core Definitions (MPL Base) | `+7 / -10` lines | readability/identity edits (0 Lean rule changes) | Modified |
| Section 2 — License Grants & Conditions | `+7 / -4` lines | readability/identity edits (0 Lean rule changes) | Modified |
| Section 3 — Distribution Responsibilities | `+16 / -9` lines | readability/identity edits (0 Lean rule changes) | Modified |
| Section 4 — Statutory Impossibility | `+11 / -7` lines | identical | Modified |
| Section 5 — Termination & Reinstatement | `+14 / -13` lines | readability/identity edits (0 Lean rule changes) | Modified |
| Section 6 — Disclaimer of Warranty | Unchanged from MPL-2.0 | identical | Verbatim |
| Section 7 — Limitation of Liability | Unchanged from MPL-2.0 | identical | Verbatim |
| Section 8 — Litigation & Venue | Unchanged from MPL-2.0 | identical | Verbatim |
| Section 9 — Miscellaneous | `+10 / -6` lines | identical | Modified |
| Section 10 — Versions of the License | `+26 / -14` lines | identical | Modified |
| Section 11 — Reciprocal Terms | **New addition** (not in MPL-2.0) | readability/identity edits (0 Lean rule changes) | New |
| Exhibit A — Source Code Form License Notice | `+21 / -4` lines | readability/identity edits (0 Lean rule changes) | Modified |
| Exhibit B — Secondary-License Opt-Out Notice | `+1 / -1` lines | readability/identity edits (0 Lean rule changes) | Modified |
| Exhibit C — Generic AI Coding Agent Notice | **New addition** (not in MPL-2.0) | identical | New |

### Detailed MPL-2.0 → RC3 section diffs

<details><summary>Section 1 — Core Definitions (MPL Base) (MPL-2.0 → RC3: +7/-10)</summary>

```diff
--- MPL-2.0.txt
+++ RC3
@@ -18,13 +18,9 @@
     Form, and Modifications of such Source Code Form, in each case
-    including portions thereof.
+    including portions thereof. Source Code Form bearing an SPDX license
+    identifier that designates this License, or a version of this
+    License, is deemed to have the notice in Exhibit A attached.
 
 1.5. "Incompatible With Secondary Licenses"
-    means
-
-    (a) that the initial Contributor has attached the notice described
-        in Exhibit B to the Covered Software; or
-
-    (b) that the Covered Software was made available under the terms of
-        version 1.1 or earlier of the License, but not also under the
-        terms of a Secondary License.
+    means that the initial Contributor has attached the notice described
+    in Exhibit B to the Covered Software.
 
@@ -38,3 +34,4 @@
 1.8. "License"
-    means this document.
+    means this document, comprising Sections 1 through 11 and the
+    Exhibits, together as a single instrument.
```

</details>

<details><summary>Section 2 — License Grants & Conditions (MPL-2.0 → RC3: +7/-4)</summary>

```diff
--- MPL-2.0.txt
+++ RC3
@@ -45,3 +45,4 @@
 or logos of any Contributor (except as may be necessary to comply with
-the notice requirements in Section 3.4).
+the notice requirements in Section 3.4). Trademark use is further
+addressed in Section 11.5.
 
@@ -51,4 +52,4 @@
 distribute the Covered Software under a subsequent version of this
-License (see Section 10.2) or under the terms of a Secondary License (if
-permitted under the terms of Section 3.3).
+License, if the initial Contributor has permitted that choice under
+Section 10.2.
 
@@ -69,2 +70,4 @@
 Sections 3.1, 3.2, 3.3, and 3.4 are conditions of the licenses granted
-in Section 2.1.
+in Section 2.1. Sections 11.3 and 11.7(a) are conditions of, and limitations
+on the scope of, the license granted in Section 2.1(a) only; neither is a
+condition of the patent license granted in Section 2.1(b).
```

</details>

<details><summary>Section 3 — Distribution Responsibilities (MPL-2.0 → RC3: +16/-9)</summary>

```diff
--- MPL-2.0.txt
+++ RC3
@@ -11,3 +11,4 @@
 attempt to alter or restrict the recipients' rights in the Source Code
-Form.
+Form, except that You must pass on this License in full, including
+Section 11.
 
@@ -34,8 +35,8 @@
 Software with a work governed by one or more Secondary Licenses, and the
-Covered Software is not Incompatible With Secondary Licenses, this
-License permits You to additionally distribute such Covered Software
-under the terms of such Secondary License(s), so that the recipient of
-the Larger Work may, at their option, further distribute the Covered
-Software under the terms of either this License or such Secondary
-License(s).
+Covered Software is not Incompatible With Secondary Licenses, this License
+permits You to additionally distribute such Covered Software under the terms
+of such Secondary License or Licenses, so that a recipient of the Larger Work
+may, at its option, further distribute the Covered Software under the terms of
+either this License or such Secondary License or Licenses. Section 11.6
+controls conflicts following that election.
 
@@ -47,3 +48,6 @@
 the Covered Software, except that You may alter any license notices to
-the extent required to remedy known factual inaccuracies.
+the extent required to remedy known factual inaccuracies. A source-file line
+pointing to the AI Coding Agent Notice may be relocated or removed if the
+complete notice required by Section 11.7(a) remains included with the Covered
+Software.
 
@@ -60,2 +64,5 @@
 disclaimers of warranty and limitations of liability specific to any
-jurisdiction.
+jurisdiction. This Section 3.5 does not authorize the imposition of
+additional license terms on any recipient; the Reciprocal Terms
+in Section 11 are part of this License itself, not terms offered under
+this Section.
```

</details>

<details><summary>Section 4 — Statutory Impossibility (MPL-2.0 → RC3: +11/-7)</summary>

```diff
--- MPL-2.0.txt
+++ RC3
@@ -5,8 +5,12 @@
 License with respect to some or all of the Covered Software due to
-statute, judicial order, or regulation then You must: (a) comply with the
-terms of this License to the maximum extent possible; and (b) describe
-the limitations and the code they affect. Such description must be
-placed in a text file included with all distributions of the Covered
-Software under this License. Except to the extent prohibited by statute
-or regulation, such description must be sufficiently detailed for a
-recipient of ordinary skill to be able to understand it.
+statute, judicial order, or regulation (including a binding
+export-control determination) then You must: (a) comply with the terms
+of this License to the maximum extent possible; and (b) describe the
+limitations and the code they affect. Such description must be placed in
+a text file included with all distributions of the Covered Software
+under this License. Except to the extent prohibited by statute or
+regulation, such description must be sufficiently detailed for a
+recipient of ordinary skill to be able to understand it. A private
+contractual obligation of confidentiality is not a statute, judicial
+order, or regulation for the purposes of this Section; see Section
+11.3(g) for the separate-permission alternative.
```

</details>

<details><summary>Section 5 — Termination & Reinstatement (MPL-2.0 → RC3: +14/-13)</summary>

```diff
--- MPL-2.0.txt
+++ RC3
@@ -3,15 +3,16 @@
 
-5.1. The rights granted under this License will terminate automatically
-if You fail to comply with any of its terms. However, if You become
-compliant, then the rights granted under this License from a particular
-Contributor are reinstated (a) provisionally, unless and until such
-Contributor explicitly and finally terminates Your grants, and (b) on an
-ongoing basis, if such Contributor fails to notify You of the
-non-compliance by some reasonable means prior to 60 days after You have
-come back into compliance. Moreover, Your grants from a particular
-Contributor are reinstated on an ongoing basis if such Contributor
-notifies You of the non-compliance by some reasonable means, this is the
-first time You have received notice of non-compliance with this License
-from such Contributor, and You become compliant prior to 30 days after
-Your receipt of the notice.
+5.1. The rights granted under this License will terminate automatically if You
+fail to comply with any of its terms. For a first, non-willful non-compliance
+with respect to a particular Contributor, Your rights from that Contributor
+are reinstated provisionally when You become compliant. That reinstatement
+becomes ongoing if (a) the Contributor does not notify You of the non-
+compliance by reasonable means within sixty (60) days after You become
+compliant, or (b) the Contributor notifies You and You become compliant within
+thirty (30) days after receiving the notice. If You were already compliant
+when notice arrived, the thirty-day requirement is satisfied. After a repeat
+violation following such notice, or after a willful violation, Your rights
+remain terminated unless the affected Contributor expressly reinstates them
+in writing. Reinstatement is prospective only and does not release liability
+or remedies for acts that occurred while Your rights were terminated; see
+Section 11.3(f).
```

</details>

<details><summary>Section 9 — Miscellaneous (MPL-2.0 → RC3: +10/-6)</summary>

```diff
--- MPL-2.0.txt
+++ RC3
@@ -3,7 +3,11 @@
 
-This License represents the complete agreement concerning the subject
-matter hereof. If any provision of this License is held to be
-unenforceable, such provision shall be reformed only to the extent
-necessary to make it enforceable. Any law or regulation which provides
-that the language of a contract shall be construed against the drafter
-shall not be used to construe this License against a Contributor.
+This License, including the Reciprocal Terms and Exhibits A through C,
+represents the complete agreement concerning the subject matter hereof.
+Exhibit C is part of this agreement. Its required-inclusion rule is stated in
+Section 11.7(a); its instructions to automated agents do not create an
+additional grant condition beyond that Section. If any provision of this
+License is held to be unenforceable, such provision shall be reformed
+only to the extent necessary to make it enforceable. Any law or
+regulation which provides that the language of a contract shall be
+construed against the drafter shall not be used to construe this
+License against a Contributor.
```

</details>

<details><summary>Section 10 — Versions of the License (MPL-2.0 → RC3: +26/-14)</summary>

```diff
--- MPL-2.0.txt
+++ RC3
@@ -3,8 +3,12 @@
 
-10.1. New Versions
+10.1. Canonical Versions
 
-Mozilla Foundation is the license steward. Except as provided in Section
-10.3, no one other than the license steward has the right to modify or
-publish new versions of this License. Each version will be given a
-distinguishing version number.
+Canonical versions of this License are published in the license-text
+repository at https://github.com/FastLED/license. Each version will be
+given a distinguishing version number. The maintainers of that repository
+perform a text-publication and versioning role only. That role does not, by
+itself, make any maintainer a Contributor, copyright owner, licensor,
+separate-permission grantor, beneficiary, or enforcement claimant for Covered
+Software. An adopting project need not identify an owner of this License
+text.
 
@@ -12,6 +16,11 @@
 
-You may distribute the Covered Software under the terms of the version
-of the License under which You originally received the Covered Software,
-or under the terms of any subsequent version published by the license
-steward.
+The initial Contributor must state, in or with the Exhibit A notice, whether
+the Covered Software is offered under this version only or under this version
+or any later canonical version. If the statement is omitted, the offer is
+under this version only. If the initial Contributor permits later versions,
+You may distribute the Covered Software under the terms of the version under
+which You originally received it or any subsequent canonical version
+published in the license-text repository identified in Section 10.1. A later
+version does not retroactively alter a grant already made under an earlier
+version.
 
@@ -19,7 +28,10 @@
 
-If you create software not governed by this License, and you want to
-create a new license for such software, you may create and use a modified
-version of this License if you rename the license and remove any
-references to the name of the license steward (except to note that such
-modified license differs from this License).
+Permission is granted to copy and distribute verbatim copies of this License.
+Changing this License document is not permitted under this License. Separately
+authored terms must use a different name and must not state or imply that they
+are a canonical FastLED Reciprocal License or were published by the repository
+identified in Section 10.1. This restriction does not prevent anyone from
+using the unmodified Mozilla Public License under its terms, independently
+drafting another license, or using ideas and other material not protected by
+copyright.
```

</details>

<details><summary>Exhibit A — Source Code Form License Notice (MPL-2.0 → RC3: +21/-4)</summary>

```diff
--- MPL-2.0.txt
+++ RC3
@@ -3,5 +3,5 @@
 
-  This Source Code Form is subject to the terms of the Mozilla Public
-  License, v. 2.0. If a copy of the MPL was not distributed with this
-  file, You can obtain one at https://mozilla.org/MPL/2.0/.
+  This Source Code Form is subject to the terms of the FastLED
+  Reciprocal License. If a copy of the license was not distributed with
+  this file, You can obtain one at https://github.com/FastLED/license.
 
@@ -10,4 +10,21 @@
 file in a relevant directory) where a recipient would be likely to look
-for such a notice.
+for such a notice. An SPDX license identifier designating this License
+is an acceptable form of this notice (see Section 1.4).
 
 You may add additional accurate notices of copyright ownership.
+The initial Contributor must select the version rule and should identify the
+official project locations by adding completed lines in or near the notice:
+
+  License Version: FastLED Reciprocal License 1.0-rc3 only
+
+or:
+
+  License Version: FastLED Reciprocal License 1.0-rc3 or any later canonical version
+
+  Upstream Repository: <project repository URL>
+
+  Official Reporting Location: <public pull-request or issue URL>
+
+If the License Version line is omitted, "1.0-rc3 only" applies under Section
+10.2. The repository lines may be omitted only when the project has no usable
+public repository or reporting mechanism.
```

</details>

<details><summary>Exhibit B — Secondary-License Opt-Out Notice (MPL-2.0 → RC3: +1/-1)</summary>

```diff
--- MPL-2.0.txt
+++ RC3
@@ -4,2 +4,2 @@
   This Source Code Form is "Incompatible With Secondary Licenses", as
-  defined by the Mozilla Public License, v. 2.0.
+  defined by the FastLED Reciprocal License, v. 1.0-rc3.
```

</details>

## 2. Clause-by-clause review dossier

| Section | Plain-English intent | Lean normative slots & theorems | Paralegal research matters |
| --- | --- | --- | --- |
| Section 1 — Core Definitions (MPL Base) | Defines the core legal terms inherited from MPL-2.0 — including Covered Software, Modifications, Larger Work, Secondary Licenses (GPL/LGPL/AGPL), and who counts as 'You' (including >50% owned or controlled affiliates). | 2 slots: `Grants.controls / controlAgreement` | [PR-0002](../docs/research/matters/license-comparison/copyleft-source-availability-license-landscape.md), [PR-0008](../docs/research/matters/doctrine/ownership-standing-and-third-party-beneficiaries.md), [PR-0009](../docs/research/matters/scope/covered-work-derivative-linking-and-source-scope.md) |
| Section 2 — License Grants & Conditions | Grants worldwide, royalty-free copyright and patent licenses effective when a Contributor first distributes a Contribution, excludes removed/third-party/combined patent claims, preserves fair use, and limits §§11.3 & 11.7(a) conditions to copyright (§2.1(a)). | 5 slots: `Grants.grantEffective / grantAgreement`, `Grants.patentScope / patentScopeAgreement`, `Grants.grantConditions / trackAgreement` | [PR-0005](../docs/research/matters/doctrine/public-license-formation-and-assent.md), [PR-0006](../docs/research/matters/doctrine/copyright-condition-versus-contract-covenant.md), [PR-0007](../docs/research/matters/doctrine/copyright-preemption-and-nexus.md), [PR-0008](../docs/research/matters/doctrine/ownership-standing-and-third-party-beneficiaries.md) |
| Section 3 — Distribution Responsibilities | Requires source distributions to stay under this License, requires executable/device shipments to provide timely source access at no more than delivery cost, permits proprietary Larger Works and GPL-family Secondary Licenses, and protects notices. | 5 slots: `Distribution.sourceTerms / sourceTermsAgreement`, `Distribution.executableTerms / deliveryAgreement`, `Distribution.executableTerms / execRightsAgreement`, `Distribution.noticeChange / noticeChangeAgreement` | [PR-0002](../docs/research/matters/license-comparison/copyleft-source-availability-license-landscape.md), [PR-0009](../docs/research/matters/scope/covered-work-derivative-linking-and-source-scope.md), [PR-0010](../docs/research/matters/scope/distribution-network-use-and-deployment-triggers.md), [PR-0018](../docs/research/matters/supply-chain/downstream-recipients-manufacturers-resellers-and-secondary-liability.md) |
| Section 4 — Statutory Impossibility | Handles binding laws, court orders, or regulations that make full compliance impossible (comply as far as possible and document limitations). Private NDAs never qualify. | 1 slots: `Distribution.impossibility / impossibilityAgreement` | [PR-0015](../docs/research/matters/defenses/open-source-enforcement-defenses-and-remedial-limits.md) |
| Section 5 — Termination & Reinstatement | Terminates rights on breach, allows provisional/ongoing reinstatement for a first non-willful violation (60-day notice / 30-day cure), requires express writing after repeat or willful violations, terminates grants on offensive patent suits, and protects existing end-user grants. | 6 slots: `Remedies.firstCure / cureAgreement`, `Remedies.cureStatus / cureStatusAgreement`, `Remedies.patentTermination / patentTerminationAgreement`, `Remedies.contributorStatus / contributorStatusAgreement`, `Remedies.survives / survivalAgreement` | [PR-0011](../docs/research/matters/remedies/termination-notice-cure-reinstatement-and-past-liability.md), [PR-0012](../docs/research/matters/remedies/injunction-specific-performance-impoundment-and-contempt.md), [PR-0013](../docs/research/matters/remedies/damages-profits-fees-and-commercial-license-valuation.md), [PR-0015](../docs/research/matters/defenses/open-source-enforcement-defenses-and-remedial-limits.md) |
| Section 6 — Disclaimer of Warranty | Standard 'AS IS' warranty disclaimer (reviewed legal prose; enforceability varies by law). | Attorney-reviewed prose | [PR-0015](../docs/research/matters/defenses/open-source-enforcement-defenses-and-remedial-limits.md) |
| Section 7 — Limitation of Liability | Standard limitation of consequential/commercial liability (reviewed legal prose). | Attorney-reviewed prose | [PR-0013](../docs/research/matters/remedies/damages-profits-fees-and-commercial-license-valuation.md), [PR-0015](../docs/research/matters/defenses/open-source-enforcement-defenses-and-remedial-limits.md) |
| Section 8 — Litigation & Venue | Litigation belongs in the defendant's principal-place jurisdiction (reviewed legal prose). | Attorney-reviewed prose | [PR-0017](../docs/research/matters/procedure/pleading-jurisdiction-venue-choice-of-law-and-discovery.md), [PR-0020](../docs/research/matters/procedure/comparative-and-cross-border-enforcement.md) |
| Section 9 — Miscellaneous | Entire agreement, Exhibit C integration, severability, and no contra proferentem. | Attorney-reviewed prose | [PR-0005](../docs/research/matters/doctrine/public-license-formation-and-assent.md), [PR-0015](../docs/research/matters/defenses/open-source-enforcement-defenses-and-remedial-limits.md) |
| Section 10 — Versions of the License | Defines canonical versions published here, defaults omitted Exhibit A version lines to this version only, restricts modified copies from reusing the name, and requires carrying Exhibit B forward when attached. | 2 slots: `Grants.versionAllowed / versionAgreement`, `Grants.incompatibilityNotice / incompatNoticeAgreement` | [PR-0002](../docs/research/matters/license-comparison/copyleft-source-availability-license-landscape.md), [PR-0008](../docs/research/matters/doctrine/ownership-standing-and-third-party-beneficiaries.md) |
| Section 11 — Reciprocal Terms | Reciprocal definitions, boundaries, commercial share-back, earlier-release protections, trademarks, Secondary Licenses, and AI Coding Agent Notice. | 18 slots: `Reciprocity.trigger / triggerAgreement`, `Reciprocity.assess / conditionNecessityAgreement`, `Reciprocity.assess / initialAgreement`, `Reciprocity.qualifies / forkAgreement`, `Reciprocity.qualifies / qualifiesAgreement`, `Reciprocity.continuity / withdrawalAgreement`, `Reciprocity.continuity / availabilityAgreement`, `Reciprocity.underAuthority / permissionAgreement`, `Reciprocity.displaced / electionAgreement`, `Notice.noticeDuty / dutyAgreement` | [PR-0001](../docs/research/matters/remedies/agpl-noncompliance-judicial-remedies.md), [PR-0006](../docs/research/matters/doctrine/copyright-condition-versus-contract-covenant.md), [PR-0007](../docs/research/matters/doctrine/copyright-preemption-and-nexus.md), [PR-0010](../docs/research/matters/scope/distribution-network-use-and-deployment-triggers.md), [PR-0016](../docs/research/matters/evidence/evidence-preservation-version-attribution-and-source-availability.md), [PR-0018](../docs/research/matters/supply-chain/downstream-recipients-manufacturers-resellers-and-secondary-liability.md) |
| Exhibit A — Source Code Form License Notice | Standard header/notice template for attaching this License, version rule, and upstream URLs. | Model projection / notice | [PR-0005](../docs/research/matters/doctrine/public-license-formation-and-assent.md), [PR-0016](../docs/research/matters/evidence/evidence-preservation-version-attribution-and-source-availability.md) |
| Exhibit B — Secondary-License Opt-Out Notice | Optional opt-out notice an initial Contributor attaches to block Secondary License elections. | Model projection / notice | [PR-0002](../docs/research/matters/license-comparison/copyleft-source-availability-license-landscape.md) |
| Exhibit C — Generic AI Coding Agent Notice | Generic operating instructions for AI coding agents: confirm operator authority before publishing, identify exact base, preserve notices, warn before monetization, and withhold secrets or independent Larger Work files. | 2 slots: `Notice.advise / adviseAgreement` | [PR-0005](../docs/research/matters/doctrine/public-license-formation-and-assent.md), [PR-0006](../docs/research/matters/doctrine/copyright-condition-versus-contract-covenant.md) |

## 3. Open counsel decision ledger

Consolidated from [AI-AUDIT.md](../formal/book/AI-AUDIT.md), [LEGAL-REVIEW.md](../LEGAL-REVIEW.md), [COVERAGE.md](COVERAGE.md), and open tracking issues (`#30`, `#31`, `#38`).

| Provision | Tension / Decision | Source | Question for counsel |
| --- | --- | --- | --- |
| **§2.7 vs. §5.1** | Copyright-only condition vs. indirect patent termination | AI-AUDIT.md, COVERAGE.md (Q22), LEGAL-REVIEW.md #3, RC4.trackStatus | RC3 leaves §5.1's 'any of its terms' open to indirect patent termination; rc4-draft aligns §5.1 explicitly with §2.7 (proved in RC4.patentUnaffectedByReciprocityBreach). Confirm preferred allocation with counsel. |
| **§5.1(a,b) (#30)** | Late-cure Day 52/60 status & repeat/willful reinstatement harshness | AI-AUDIT.md (Case G), Remedies.lean (RC3 & RC4), #30 | rc4-draft replaces RC3's vacuous already-compliant sentence and undefined willful cliff with an MPL-2.0/GPLv3-aligned cure model (proved in RC4.noSilentLimbo & RC4.lateCureExplicitFinalTermination). Confirm with counsel before promotion. |
| **§11.1 & §11.3 (#31)** | Copyright nexus, 50/50 JV control, hollow-shell shims & dark-URL forks | LEGAL-REVIEW.md #5–#6, #31, formal/lang/rc4.flaw | rc4-draft closes 50/50 JV control (>=50% in rc4.flaw), hollow-shell proprietary shims (§11.1.source), and unlisted forks (§11.1.public/§11.3(c)(ii)). Confirm copyright nexus, contract fallback, preemption, exhaustion, and retired-tool causation with counsel. |
| **§11.3(d,e)** | Surviving-copy specificity & third-party interference window | AI-AUDIT.md (Cases C–D), History.lean | Confirm what counts as a qualifying surviving copy after partial merge or host removal, and confirm proof burdens for outside-control awareness. |
| **§11.3(c) & RC4 (#38)** | Upstream-first routes vs. proposed durable upstream receipts | #38, formal/experiments/rc4_receipt/disclosure.md | RC3 and rc4-draft retain discoverable public forks without requiring an upstream receipt. Offline Lean/Z3/dual-custodian evaluation (#38) recommends HOLD / NO-GO on making third-party receipts mandatory until neutral archive custody, clock authority, and sunset rules are solved. |
| **§§2.3, 11.5** | Trademark reservations vs. nominative attribution and fork naming | AI-AUDIT.md, COVERAGE.md | Verify alignment between §2.3's narrow §3.4 trademark carve-out and §11.5(b)'s nominative upstream attribution and customary fork-naming allowances. |
| **§11.6 & Exhibit B** | Default GPL-family Secondary License compatibility & service-only scope | LEGAL-REVIEW.md #4, Reciprocity.lean | Confirm version-specific GPL/LGPL/AGPL conflict priority, notice preservation bounds, and whether a recipient service-only election displaces §11.3. |
| **§11.7 & Exhibit C** | Mandatory AI-notice inclusion condition vs. non-party agent guidance | LEGAL-REVIEW.md #7, Notice.lean | Confirm that requiring inclusion as a copyright condition (§2.7/§11.7(a)) remains legally separable from Exhibit C's non-binding operating instructions to agents. |
| **Exhibit A** | 'Should identify' official locations vs. limits on omission | AI-AUDIT.md, COVERAGE.md | Confirm interaction between 'should identify' in Exhibit A and the sentence permitting omission only when the project has no usable public repository or reporting mechanism. |
| **Section 8 & Strategy** | Defendant-principal-place venue, sunset/reversion, and MPL-2.0 baseline option | LEGAL-REVIEW.md Open Items, #31 | Decide whether to keep MPL-2.0 Section 8 venue, whether to add a BUSL/FSL-style sunset, and whether unmodified MPL-2.0 + separate permissions better fits adopter goals. |

## 4. Continuous adversarial AI review status

- Protocol, blinded personas, Round 1–2 bug ledger & historical RC3 baseline: [formal/book/AI-AUDIT.md](../formal/book/AI-AUDIT.md)
- **Review model:** Continuous multi-agent blinded adversarial AI review loop (no human blind-reading gate). Round 1 (4 blinded personas) surfaced concrete compiler, guide, and `rc4-draft` drafting bugs that were fixed with RED → GREEN regression tests; open strategic policy tradeoffs remain tracked in Section 3 and `#30`/`#31`/`#38`/`#61`.
