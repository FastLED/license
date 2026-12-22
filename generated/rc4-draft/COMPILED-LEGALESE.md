# FastLED Reciprocal License — Compiled Operative Legalese (rc4-draft)

Compiled deterministically from typed `.flaw` legal logic statements (`formal/lang/rc4.flaw`) into idiomatic operative legal English with strict bidirectional AST round-trip recovery and Lean 4 semantic verification (`rc4-draft` candidate; companion to `generated/rc4-draft/LICENSE`).

## §1.14 — control_threshold (definition)

Section 1.14 (Control Threshold). "You" includes any entity controlled by, controlling, or under common control with the actor, where control means the power to direct management or ownership of at least fifty percent (50%) of the outstanding shares or beneficial ownership of such entity.

_Verified Lean semantics: `Book.controlTest / RC4`._

## §2.2 — grant_effective (rule)

Section 2.2 (Effective Date of Grants). Each Contributor's copyright and patent grants take effect on the date that Contributor first distributes such Contribution.

_Verified Lean semantics: `Grants.grantEffective`._

## §2.3 — patent_exclusions (prohibition)

Section 2.3 (Patent Grant Exclusions). No patent license is granted for code that a Contributor has removed from Covered Software, for infringements caused by Your and any other third party's modifications of Covered Software or by combinations of its Contributions with other software outside its Contributor Version, or under Patent Claims infringed by Covered Software in the absence of its Contributions.

_Verified Lean semantics: `Grants.patentScope`._

## §2.7 — grant_track_conditions (condition)

Section 2.7 (Conditions of Grants). Sections 3.1 through 3.4 are conditions of both grants, whereas Sections 11.3 and 11.7(a) are conditions of the copyright grant in Section 2.1(a) only and are not conditions of the patent grant in Section 2.1(b). For clarity, a failure to comply solely with Section 11.3, Section 11.7(a), or both does not condition or terminate the patent license in Section 2.1(b), even if that failure also implicates Sections 3.1, 3.2, 3.3, or 3.4.

_Verified Lean semantics: `Grants.grantConditions / RC4.trackStatus`._

## §3.1 — source_distribution (rule)

Section 3.1 (Source Distribution). All Covered Software distributed in Source Code Form must remain governed by this License, inform recipients how to obtain a copy and include the full License text, and You may not restrict or alter the recipients' rights in that Source Code Form.

_Verified Lean semantics: `Distribution.sourceTerms`._

## §3.2 — executable_distribution (rule)

Section 3.2 (Executable Distribution). Covered Software distributed in Executable Form must also be made available in Source Code Form under Section 3.1, informing recipients how to obtain it in a timely manner by reasonable means for no more than the cost of distribution, provided that any separate executable license does not attempt to limit or alter the recipients' rights in the Source Code Form.

_Verified Lean semantics: `Distribution.executableTerms`._

## §3.4 — notice_alteration (prohibition)

Section 3.4 (Notice Integrity). You may not remove or alter the substance of any license notice in Source Code Form, except for necessary factual corrections, or relocating or removing a source-file pointer to the AI Coding Agent Notice while keeping the complete notice required by Section 11.7(a) included.

_Verified Lean semantics: `Distribution.noticeChange`._

## §4 — statutory_impossibility (rule)

Section 4 (Inability to Comply). Only binding statute, judicial order, or regulation excuses affected terms upon maximum compliance and written description; a private contractual or non-disclosure obligation is not a statutory impossibility excuse.

_Verified Lean semantics: `Distribution.impossibility`._

## §5.1 — termination_and_cure (rule)

Section 5.1 (Termination and Cure). Rights conditioned on a term (as stated in Section 2.7) terminate automatically upon non-compliance and reinstate provisionally with respect to a particular Contributor when You become compliant with that term. If You have not previously received notice of non-compliance from that Contributor, that reinstatement becomes ongoing (and cannot be defeated by written final termination) if (a) that Contributor does not notify You of the non-compliance prior to sixty (60) days after compliance, or (b) You are already compliant when that first notice arrives or become compliant within thirty (30) days after receiving it. For a repeat violation after prior notice or a late cure, provisional reinstatement converts to ongoing sixty (60) days after You both become compliant and notify that Contributor in writing of compliance, unless that Contributor explicitly and finally terminates those rights in writing (whether before or within that sixty-day period), in which case they remain terminated unless expressly reinstated in writing. Reinstatement is prospective only and does not release claims for earlier unlicensed acts.

_Verified Lean semantics: `RC4.cureStatus`._

## §5.2 — patent_litigation_termination (rule)

Section 5.2 (Patent Litigation Termination). Initiating patent litigation alleging that a Contributor Version directly or indirectly infringes any patent (excluding declaratory judgment actions, counter-claims, and cross-claims) terminates Your rights from any and all Contributors.

_Verified Lean semantics: `Remedies.contributorStatus`._

## §5.3 — end_user_survival (rule)

Section 5.3 (Survival of End-User Licenses). End-user license agreements (excluding distributors and resellers) validly granted by You or Your distributors strictly prior to termination survive termination of Your rights under this License.

_Verified Lean semantics: `Remedies.survives`._

## §10.2 — default_version (rule)

Section 10.2 (Default License Version). If an adopting notice omits a version selection, the Covered Software is offered under this version only.

_Verified Lean semantics: `Grants.versionAllowed`._

## §10.4 — secondary_incompat_notice (obligation)

Section 10.4 (Secondary License Incompatibility Notice). When the initial Contributor marks Covered Software Incompatible With Secondary Licenses, distributors must retain the Exhibit B notice with the Covered Software.

_Verified Lean semantics: `Grants.incompatibilityNotice`._

## §11.1 — monetization_triggers (definition)

Section 11.1 (Monetization Triggers and Exclusions). A Monetization Event occurs when You (or a person acting under Your authority) receive or become entitled to consideration involving a version of Modified Covered Software that You created, commissioned, or control through: (a) selling or transferring it or a product embodying it; (b) providing a commercial or hosted service that the version Materially Enables; (c) internal use that Materially Enables a monetized offering; or (d) tied funding for an offering that the version Materially Enables. Private non-monetized development, bona fide education or media commentary (provided it does not sell or provide for consideration usable Modified Covered Software, access to it, or a commercial product, service, or deliverable it Materially Enables), and unrestricted donations are not Monetization Events; intra-group, exclusive-contractor, and passive-reseller rules apply separately.

_Verified Lean semantics: `Reciprocity.trigger`._

## §11.3(a) — public_availability (condition)

Section 11.3(a) (Public Availability Condition). You may use, reproduce, modify, or distribute a version of Modified Covered Software in connection with a Monetization Event only if, on or before the date of the earliest Monetization Event for that version (measured in the time zone of the acting entity's principal place of business (or residence for an individual, or UTC if none)), its complete Compliance Source is Publicly Available through a mechanism in Section 11.3(c). Where consideration or tied funding is received or becomes due before a version exists or is placed into monetized use, its deadline is no later than the date it is first deployed, distributed, or used to develop, fulfill, or operate the monetized offering.

_Verified Lean semantics: `Reciprocity.assess`._

## §11.3(c) — official_routes (rule)

Section 11.3(c) (Upstream-First Mechanisms). Official mechanisms are (i) a public pull request independently preserving complete Compliance Source or exact-base delta, (ii) a Publicly Available upstream fork that identifies the exact upstream commit or release, on the fork's default branch or a clearly identified branch, tag, or release, listed in the hosting platform's public fork network or linked publicly at the Official Reporting Location, or (iii) a reproducible public patch report at the Official Reporting Location identifying the exact upstream base accompanied by a short description of the Modifications. Only if no usable official mechanism exists may You publish at another Publicly Available location; convenience alone does not permit bypassing an available official mechanism.

_Verified Lean semantics: `Reciprocity.qualifies`._

## §11.3(d,e) — continuing_availability (rule)

Section 11.3(d,e) (Continuing Availability and Interference). You must not intentionally withdraw, delete, rewrite history to erase, or render inaccessible published Compliance Source (except where the complete material remains independently preserved in an official upstream commit, pull request, or report). If third-party interference, rejection, or accidental or unintentional deletion or outage removes public access, You remain compliant with no breach during the restoration window by restoring access or republishing through another usable Section 11.3(c) mechanism (or, if none is usable, another Publicly Available location) within thirty (30) days after becoming aware or receiving written notice.

_Verified Lean semantics: `Reciprocity.continuity`._

## §11.3(g) — separate_permission (rule)

Section 11.3(g) (Separate Written Permission). Separate written permission excuses Section 11.3 only when granted by every necessary rightsholder, or by an authorized representative of those rightsholders, for the separately authorized acts.

_Verified Lean semantics: `Reciprocity.underAuthority`._

## §11.6 — secondary_election (rule)

Section 11.6 (Secondary License Election). When Section 3.3 permits combining or electing a Secondary License, that Secondary License controls both the combining distribution under Section 3.3 and any recipient's subsequent distribution of that copy wherever its terms conflict with this License; however, combining, electing, or re-acquiring a copy does not excuse or extinguish Section 11.3 for Modifications You created, commissioned, or control prior to or outside a downstream Secondary License election. Except as stated in the preceding sentence, restrictions impermissible under the elected Secondary License do not survive valid election, while notices must be preserved to the extent that license permits.

_Verified Lean semantics: `Reciprocity.displaced`._

## §11.7 — ai_agent_notice (rule)

Section 11.7 & Exhibit C (AI Coding Agent Notice). Adopting projects, distributors of Source Code Form, and publishers of source archives or repositories under Sections 3.2 or 11.3 must include the complete Exhibit C notice. An automated agent is not a contracting party merely by reading Exhibit C, and Exhibit C guidance creates no additional license conditions, damages, or remedies beyond Section 11.7(a). Under Exhibit C guidance, an agent must ask its operator to confirm authority before publishing and should avoid publishing secrets, credentials, or personal data.

_Verified Lean semantics: `Notice.noticeDuty`._
