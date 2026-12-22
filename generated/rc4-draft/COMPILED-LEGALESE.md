# FastLED Reciprocal License — Compiled Operative Legalese (rc4-draft)

Compiled deterministically from typed `.flaw` legal logic statements (`formal/lang/rc4.flaw`) into idiomatic operative legal English with strict bidirectional AST round-trip recovery and Lean 4 semantic verification (`rc4-draft` candidate; companion to `generated/rc4-draft/LICENSE`).

## §1.14 — control_threshold (definition)

Section 1.14 (Control Threshold). "You" includes any entity controlled by, controlling, or under common control with the actor, where control means the power to direct management or ownership of at least fifty percent (50%) of the outstanding shares or beneficial ownership of such entity.

_Verified Lean semantics: `Book.controlAgreement / RC3.controls`._

## §2.2 — grant_effective (rule)

Section 2.2 (Effective Date of Grants). Each Contributor's copyright and patent grants take effect on the date that Contributor first distributes such Contribution.

_Verified Lean semantics: `Book.grantAgreement / RC3.grantEffective`._

## §2.3 — patent_exclusions (prohibition)

Section 2.3 (Patent Grant Exclusions). No patent license is granted for code that a Contributor has removed from Covered Software, for infringements caused by Your and any other third party's modifications of Covered Software or by combinations of its Contributions with other software outside its Contributor Version, or under Patent Claims infringed by Covered Software in the absence of its Contributions.

_Verified Lean semantics: `Book.Normative.patentScopeAgreement / RC3.patentScope`._

## §2.7 — grant_track_conditions (condition)

Section 2.7 (Conditions of Grants). Sections 3.1 through 3.4 are conditions of both grants, whereas Sections 11.3 and 11.7(a) are conditions of the copyright grant in Section 2.1(a) only and are not conditions of the patent grant in Section 2.1(b).

_Verified Lean semantics: `Book.trackAgreement / RC3.grantConditions`._

## §3.1 — source_distribution (rule)

Section 3.1 (Source Distribution). All Covered Software distributed in Source Code Form must remain governed by this License, inform recipients how to obtain a copy and include the full License text, and You may not restrict or alter the recipients' rights in that Source Code Form.

_Verified Lean semantics: `Book.Normative.sourceTermsAgreement / RC3.sourceTerms`._

## §3.2 — executable_distribution (rule)

Section 3.2 (Executable Distribution). Covered Software distributed in Executable Form must also be made available in Source Code Form under Section 3.1, informing recipients how to obtain it in a timely manner by reasonable means for no more than the cost of distribution, provided that any separate executable license does not attempt to limit or alter the recipients' rights in the Source Code Form.

_Verified Lean semantics: `Book.deliveryAgreement & execRightsAgreement / RC3.executableTerms`._

## §3.4 — notice_alteration (prohibition)

Section 3.4 (Notice Integrity). You may not remove or alter the substance of any license notice in Source Code Form, except for necessary factual corrections, or relocating or removing a source-file pointer to the AI Coding Agent Notice while keeping the complete notice required by Section 11.7(a) included.

_Verified Lean semantics: `Book.Normative.noticeChangeAgreement / RC3.noticeChange`._

## §4 — statutory_impossibility (rule)

Section 4 (Inability to Comply). Only binding statute, judicial order, or regulation excuses affected terms upon maximum compliance and written description; a private contractual or non-disclosure obligation is not a statutory impossibility excuse.

_Verified Lean semantics: `Book.Normative.impossibilityAgreement / RC3.impossibility`._

## §5.1 — termination_and_cure (rule)

Section 5.1 (Termination and Cure). Rights conditioned on a term (as stated in Section 2.7) terminate automatically upon non-compliance and reinstate provisionally with respect to a particular Contributor when You become compliant. That reinstatement becomes ongoing if (a) the Contributor does not notify You within sixty (60) days after You become compliant, or (b) this is the first notice from that Contributor and You become compliant within thirty (30) days after receiving the notice. For a repeat violation after prior notice or a late cure, provisional reinstatement converts to ongoing after sixty (60) days unless the Contributor explicitly and finally terminates those rights in writing within that window. Reinstatement is prospective only and does not release claims for earlier unlicensed acts.

_Verified Lean semantics: `Book.cureAgreement & cureStatusAgreement / RC3.cureStatus`._

## §5.2 — patent_litigation_termination (rule)

Section 5.2 (Patent Litigation Termination). Initiating patent litigation alleging that a Contributor Version directly or indirectly infringes any patent, (excluding declaratory judgment actions, counter-claims, and cross-claims), terminates Your rights from any and all Contributors.

_Verified Lean semantics: `Book.Normative.patentTerminationAgreement & contributorStatusAgreement`._

## §5.3 — end_user_survival (rule)

Section 5.3 (Survival of End-User Licenses). End-user license agreements (excluding distributors and resellers) validly granted by You or Your distributors strictly prior to termination survive termination of Your rights under this License.

_Verified Lean semantics: `Book.survivalAgreement / RC3.survives`._

## §10.2 — default_version (rule)

Section 10.2 (Default License Version). If an adopting notice omits a version selection, the Covered Software is offered under this version only.

_Verified Lean semantics: `Book.versionAgreement / RC3.versionAllowed`._

## §10.4 — secondary_incompat_notice (obligation)

Section 10.4 (Secondary License Incompatibility Notice). When the initial Contributor marks Covered Software Incompatible With Secondary Licenses, distributors must retain the Exhibit B notice with the Covered Software.

_Verified Lean semantics: `Book.Normative.incompatNoticeAgreement / RC3.incompatibilityNotice`._

## §11.1 — monetization_triggers (definition)

Section 11.1 (Monetization Triggers and Exclusions). A Monetization Event occurs when You (or a person acting under Your authority) receive or become entitled to consideration involving a version of Modified Covered Software that You created, commissioned, or control through: (a) selling or transferring it or a product embodying it; (b) providing a commercial or hosted service that the version Materially Enables; (c) internal use that Materially Enables a monetized offering; or (d) tied funding for an offering that the version Materially Enables. Private non-monetized development, bona fide education or media commentary (provided it does not sell or provide for consideration usable Modified Covered Software, access to it, or a commercial product, service, or deliverable it Materially Enables), and unrestricted donations are not Monetization Events; intra-group, exclusive-contractor, and passive-reseller rules apply separately.

_Verified Lean semantics: `Book.Normative.triggerAgreement / RC3.trigger`._

## §11.3(a) — public_availability (condition)

Section 11.3(a) (Public Availability Condition). You may use, reproduce, modify, or distribute a version of Modified Covered Software in connection with a Monetization Event only if, on or before the date of the earliest Monetization Event for that version (measured in the time zone of Your principal place of business), its complete Compliance Source is Publicly Available through a mechanism in Section 11.3(c).

_Verified Lean semantics: `Book.initialAgreement & conditionNecessityAgreement / RC3.assess`._

## §11.3(c) — official_routes (rule)

Section 11.3(c) (Upstream-First Mechanisms). Official mechanisms are (i) a public pull request preserving complete Compliance Source or exact-base delta, (ii) a Publicly Available upstream fork that identifies the exact upstream commit or release, or (iii) a reproducible public patch report identifying the exact upstream base accompanied by a short description of the Modifications. Only if no usable official mechanism exists may You publish at another Publicly Available location; convenience alone does not permit bypassing an available official mechanism.

_Verified Lean semantics: `Book.forkAgreement & qualifiesAgreement / RC3.qualifies`._

## §11.3(d,e) — continuing_availability (rule)

Section 11.3(d,e) (Continuing Availability and Interference). You must not intentionally withdraw, delete, or render inaccessible published Compliance Source (except where the complete material remains independently preserved in an official upstream commit, pull request, or report). If interference outside Your control removes public access, You remain compliant with no breach during the outside-control window by republishing within thirty (30) days of becoming aware.

_Verified Lean semantics: `Book.availabilityAgreement & withdrawalAgreement / RC3.continuity`._

## §11.3(g) — separate_permission (rule)

Section 11.3(g) (Separate Written Permission). Separate written permission excuses Section 11.3 only when granted by every necessary rightsholder, or by an authorized representative of those rightsholders, for the separately authorized acts.

_Verified Lean semantics: `Book.permissionAgreement / RC3.underAuthority`._

## §11.6 — secondary_election (rule)

Section 11.6 (Secondary License Election). When Section 3.3 permits a recipient to elect a Secondary License, that Secondary License controls the recipient's distribution of that copy wherever its terms conflict with this License; restrictions impermissible under the elected Secondary License do not survive election, while notices must be preserved to the extent that license permits.

_Verified Lean semantics: `Book.electionAgreement / RC3.displaced`._

## §11.7 — ai_agent_notice (rule)

Section 11.7 & Exhibit C (AI Coding Agent Notice). Adopting projects, distributors of Source Code Form, and publishers of source archives or repositories under Sections 3.2 or 11.3 must include the complete Exhibit C notice. An automated agent is not a contracting party merely by reading Exhibit C, and Exhibit C guidance creates no additional license conditions, damages, or remedies beyond Section 11.7(a). Under Exhibit C guidance, an agent must ask its operator to confirm authority before publishing and should avoid publishing secrets, credentials, or personal data.

_Verified Lean semantics: `Book.dutyAgreement & adviseAgreement / RC3.noticeDuty & RC3.advise`._
