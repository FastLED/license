# RC3 traceability

Read against [RC3](../LICENSE) at the [pinned hashes](manifest.json). A function name
means an executable projection only. **Input** means a human must classify a fact. **Prose** means
the rule has no automated outcome. **Review** deliberately leaves a question
open for the [attorney gate](../LEGAL-REVIEW.md). These rows cover the numbered
text and exhibits. The introductory guide is informational.

Positive and negative examples sit with the definitions in
[G](Grants.lean), [D](Distribution.lean) and [R](Remedies.lean).
[P](Reciprocity.lean) and [N](Notice.lean) contain symbolic checks paired with
[commercial cases](tests/Commercial.lean) and [rule cases](tests/Rules.lean).
[H](History.lean) replays the full supplied inventory in the
[history tests](tests/Histories.lean). Run `uv run --script formal/check.py` explicitly.
The [receipt pilot](experiments/rc4_receipt/Receipt.lean) and its [tests](experiments/rc4_receipt/Receipts.lean) model
a proposed change outside this RC3 matrix. See [the comparison](experiments/rc4_receipt/disclosure.md).
[Domain](Domain.lean) and [Main](Main.lean) handle the limited JSON projections
tested in [check.py](check.py).

| Section | Evidence and limits |
| --- | --- |
| 1.1 Contributor | G grantEffective per Contributor. Input identity and valid offer, irrespective of who publishes the license text. |
| 1.2 Contributor Version | G patentScope and R patentTermination. Input exact combination and allegations. |
| 1.3 Contribution | G grantEffective. Input particular contribution and right. |
| 1.4 Covered Software | G covered. Input attachment including SPDX and file lineage, portions inherit classification. |
| 1.5 Incompatible | G incompatibilityNotice and D largerWorkTerms. Initial Exhibit B blocks election. |
| 1.6 Executable Form | G covered and D executableTerms. Input non-source form. |
| 1.7 Larger Work | G covered, D largerWorkPreservesViolation. Separate independently authored files excluded. |
| 1.8 License | Manifest pins the instrument including exhibits. Prose controls. |
| 1.9 Licensable | G offerScope. Input grantor's authority at relevant time. |
| 1.10 Modifications | G covered, P assess. Input changed file or new file containing covered material. |
| 1.11 Patent Claims | G patentScope. Input claim and causal nexus. |
| 1.12 Secondary License | D largerWorkTerms. Input qualifying GPL 2, LGPL 2.1, AGPL 3 or later combination under the same applicable license. |
| 1.13 Source Code Form | D sourceTerms. Input preferred modification form. |
| 1.14 You | G controls, including exact basis-point threshold. Apply in either direction and to each link from a common controller. Input indirect power. |
| 2.1(a,b) Grants | G offerScope, grantConditions per right. Input act within enumerated grant. Prose governs grant attributes. |
| 2.2 Effective date | G noGrantBeforeDistribution and boundary cases, first distribution by that Contributor. |
| 2.3(a–c) Limits | G removedExcluded, patentScope, third-party changes and combination exclusions. Prose for implied rights and marks. |
| 2.4 Subsequent licenses | G versionAllowed separate from offerScope, no extra grant via version selection. |
| 2.5 Representation | Prose. Belief in authorship or authority is evidentiary. |
| 2.6 Fair use | G offerScope returns outside. No decision about independent rights. |
| 2.7 Conditions | G patentConditionsIndependent, missingNoticePatentReview. Shared §§3.1–3.4 only. Review indirect §5.1 effect. |
| 3.1 Source | D sourceTerms. Check recipient information, license, rights and full text. |
| 3.2(a,b) Executable | D executableNeedsSource and Rules.deviceConditions. Input actual availability, timeliness and reasonable means. Same units for price and cost. |
| 3.3 Larger Work | D largerWorkTerms before election, P displaced after. Input proper combination. |
| 3.4 Notices | D noticeChange per edit. Input necessary factual correction. Pointer exception leaves §11.7 intact. |
| 3.5 Additional terms | D additionalTerms. Input resulting indemnity performance, assessed separately. |
| 4(a,b) Impossibility | D impossibility, confidentialityNoException. Apply only to affected term and code. Input legal prohibition, maximum compliance and required description. |
| 5.1 Termination | R cureStatus, timelyNoticeCure, noNoticeOngoing, prospectiveOnly. One incident per Contributor. Input reasonable notice received and effective writing. Day 60 remains open. Review late cure or cured repeat without prior notice. |
| 5.2 Patent litigation | R patentTermination and allContributorsTerminate. Input litigation initiated as of evaluation, with action exclusions. |
| 5.3 Survival | R survives. Input prior valid end-user grant by licensee or distributor, ordered instants even within a day. |
| 6 Warranty | Prose. Applicability of disclaimers depends on law. |
| 7 Liability | Prose. Damages, negligence and enforceability require individual facts and law. |
| 8 Litigation | Prose. Defendant's principal business jurisdiction, governing law and cross/counterclaims require legal analysis. |
| 9 Miscellaneous | N noticeDuty models limited agent effect. Entire agreement, reformation and construction of language against drafter are prose. |
| 10.1 Canonical | G versionAllowed. Input canonical status. Stewardship supplies no grant. |
| 10.2 Later versions | G versionStatement and versionAllowed. Omission fails statement requirement but defaults to received version only. |
| 10.3 Modified text | Prose. Copying, naming, independent authorship and MPL exceptions need provenance analysis. |
| 10.4 Incompatible distribution | G incompatibilityNotice checks Exhibit B carriage. |
| 11.1 Upstream Repository | P qualifies. Input identified repository or valid successor. |
| 11.1 Official Reporting Location | P qualifies. Input designation and usability. No grant inferred from hosting. |
| 11.1 Modified Covered Software | P firstDay, otherVersionFails. Assign unique version IDs per distinct state. |
| 11.1 Compliance Source | P incompleteFails. Input complete buildable source including scripts, configuration, dependency identities and versions. Separate excluded material. No omission of required covered code. |
| 11.1 Materially Enables | P trigger and retiredTool. Input substantial role or unknown. Retirement has no effect. |
| 11.1 Monetization Event (a–d) | P trigger, privateDevelopment, privateSaleFails. Input consideration or entitlement, authority and creation, commission or control. No revenue minimum. |
| 11.1 exceptions (i–iii) | P exemptNoDuty. Input private evaluation, qualifying teaching/media or untied support. A school selling a covered device uses sale. Internal transfers, exclusive contractors and passive resale alone are excluded at input. Assess distribution separately. |
| 11.1 Publicly Available | P qualifies. Input stable, readable, unrestricted access including clone and fork where applicable. No network validation. |
| 11.2 Larger works | P assess independent and ambiguous cases. Input copied or expanded code as modified. Review unclear preprocessor cases. |
| 11.3(a) Deadline | P saleDeadline and firstOfTwo. H replay reports the first confirmed and possible local calendar dates per version. Missing classifications or incomplete inventories require review unless a known violation controls. |
| 11.3(b) Standing | P timelyForkPasses. Represent continuously public complete repository by first qualifying record and continued availability. Input exact base and history. |
| 11.3(c)(i–iii) Mechanisms | P qualifies. PR complete source or independently reconstructable delta, exact-base fork, described reproducible patch. Fallback only if official channels unavailable. |
| 11.3(d) Continuity | P publication and continuity. H separates current access from past breaches. A full surviving copy includes every unmerged change. One failed fetch alone cannot prove intent. |
| 11.3(e) Interference | P blocked and continuity check a single incident and can return review for inconsistent dates. H validates ordered losses, rejects impossible dates (exit 2) and distinguishes unknown awareness from evidenced lack of awareness. The window includes day 30. |
| 11.3(f) Past acts | P lateAloneFails, R prospectiveOnly. Earlier failure persists, no inference about damages. |
| 11.3(g) Permission | P underAuthority. Input written permission covering specific acts from all necessary holders or authorized representative. |
| 11.3(h) Additional duties | D executableTerms and Rules.deviceConditions check disclosure and delivery independently. |
| 11.4 Earlier releases | G offerScope leaves previous permissions outside RC3. |
| 11.5 Marks | Prose. Necessity, attribution and independent trademark rights need factual review. |
| 11.6 Secondary | P displaced, recipientDistribution, recipientService. Input actual conflict and election on this copy. Review service-only scope. Prose for permitted extent of notice preservation. |
| 11.7(a) Inclusion | N inclusion and noticeDuty, adoption and source delivery including source-location mechanisms. |
| 11.7(b) Agent | N noticeDuty. Reading alone creates no agent duty. Advice is independent of grant conditions. |
| 11.7(c) Project details | N inclusion assumes complete unchanged generic text. Input project details supplied separately. |
| Exhibit A | G covered, locationLines and versionStatement. Input accuracy, placement and successor designations. |
| Exhibit B | G incompatibilityNotice, D largerWorkTerms, P displaced. Input original designation. |
| Exhibit C | N advise and warnOperator. Input readiness covers base, notices, scope, complete material and correct mechanism. Escalation includes preparing privately for review. No publication action. |
