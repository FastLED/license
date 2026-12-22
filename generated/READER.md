# FastLED Reciprocal License (1.0-rc3) — Layered Reader

> **Reading aid only.** The plain-text [LICENSE](LICENSE) controls. Attorney review remains pending ([LEGAL-REVIEW.md](../LEGAL-REVIEW.md)). For clickable inline definitions and layer toggles, open [READER.html](READER.html) or the interactive [DECISION.html](DECISION.html).

## Front Matter & Draft Identity

> **Plain English:** Identifies this text as an MPL-2.0 derivative, states its release-candidate SPDX ID, and clarifies that publishing the license text confers no ownership or grant authority.

#### `title` · *Layout / notice boilerplate* ([LICENSE#L31-L33](LICENSE#L31-L33))

> FastLED Reciprocal License, Version 1.0-rc3
> ===========================================

- **Defined terms used:** License

#### `origin` · *Layout / notice boilerplate* ([LICENSE#L34-L41](LICENSE#L34-L41))

> This License is a modified version of the Mozilla Public License, Version
> 2.0, created under the permission stated in Section 10.3 of that license. It
> has been renamed, differs from the Mozilla Public License, and is a single,
> self-contained instrument: Sections 1 through 10 are the adapted base terms,
> Section 11 contains the Reciprocal Terms, and the Exhibits contain
> the required notices. The Mozilla Foundation is not the steward of this
> License, has not reviewed it, and does not endorse it.

- **Defined terms used:** License

#### `inclusion` · *Layout / notice boilerplate* ([LICENSE#L42-L44](LICENSE#L42-L44))

> Exhibit C is a generic AI Coding Agent Notice and is part of this License.
> Every adopting project must include a copy as described in Section 11.7.

- **Defined terms used:** License

#### `authority` · *Layout / notice boilerplate* ([LICENSE#L45-L50](LICENSE#L45-L50))

> This License is reusable license text. A person with sufficient rights may
> apply it to any software by attaching the notice in Exhibit A. Publishing,
> maintaining, or copying this License does not itself make anyone a copyright
> owner, licensor, separate-permission grantor, or enforcement claimant for software
> that an adopting project places under it.

- **Defined terms used:** License

#### `spdx` · *Layout / notice boilerplate* ([LICENSE#L51-L52](LICENSE#L51-L52))

> The SPDX license identifier for this version is:


#### `identifier` · *Layout / notice boilerplate* ([LICENSE#L53-L54](LICENSE#L53-L54))

>   LicenseRef-FastLED-Reciprocal-1.0-rc3


#### `status` · *Layout / notice boilerplate* ([LICENSE#L55-L58](LICENSE#L55-L58))

> The "-rc3" suffix marks this text as a release candidate. The identifier
> without an "-rc" suffix is reserved for the reviewed and adopted text; see
> LEGAL-REVIEW.md in the license repository.


## Informational Quick Guide

> **Plain English:** Non-binding overview of the main rules. Always check the numbered sections if any detail matters.

#### `guide` · *Informational guide* ([LICENSE#L59-L61](LICENSE#L59-L61))

> Easy-to-read guide (informational only)
> ---------------------------------------


#### `guide.priority` · *Informational guide* ([LICENSE#L62-L65](LICENSE#L62-L65))

> This guide is not part of the legal terms and does not replace them. If this
> guide differs from Sections 1 through 11 or the Exhibits, the numbered terms
> and Exhibits control.


#### `guide.fee` · *Informational guide* ([LICENSE#L66-L68](LICENSE#L66-L68))

> * This License charges no fee for either commercial or non-commercial use.
>   Distribution requirements still apply when You give copies to others.

- **Defined terms used:** License, You

#### `guide.scope` · *Informational guide* ([LICENSE#L69-L71](LICENSE#L69-L71))

> * Unmodified Covered Software may be used commercially. The special public-
>   return condition in Section 11.3 applies only to Modified Covered Software.

- **Defined terms used:** Covered Software, Modified Covered Software

#### `guide.return` · *Informational guide* ([LICENSE#L72-L78](LICENSE#L72-L78))

> * You may develop and evaluate Modified Covered Software privately before a
>   Monetization Event. On or before the first Monetization Event for each
>   modified version, You must return the complete Compliance Source for the
>   covered portion through the official upstream project as a public pull
>   request, public fork, or complete reproducible patch, as detailed in Section
>   11.3.

- **Defined terms used:** You, Modified Covered Software, Monetization Event, Compliance Source

#### `guide.education` · *Informational guide* ([LICENSE#L79-L84](LICENSE#L79-L84))

> * Bona fide teaching, learning, scholarship, academic research, software
>   discussion, and media or social-media presentation are exempt as described
>   in Section 11.1. Selling usable Modified Covered Software or a product,
>   service, or deliverable materially enabled by it is not exempt merely
>   because the customer is an educational institution.

- **Defined terms used:** Modified Covered Software

#### `guide.secondary` · *Informational guide* ([LICENSE#L85-L90](LICENSE#L85-L90))

> * Unless an adopter attaches Exhibit B, Covered Software may be combined with
>   the named GPL-family Secondary Licenses under Section 3.3. A recipient who
>   elects a Secondary License follows that license where its terms conflict
>   with this License, while preserving applicable license and provenance
>   notices.

- **Defined terms used:** Covered Software, Secondary License, License

#### `guide.permission` · *Informational guide* ([LICENSE#L91-L95](LICENSE#L91-L95))

> * Separate written permission can come only from the applicable software
>   rightsholders or their authorized representative. No rightsholder is
>   required to offer it, and the repository that publishes this License text
>   does not supply that authority.

- **Defined terms used:** License

#### `guide.routes` · *Informational guide* ([LICENSE#L96-L98](LICENSE#L96-L98))

> When an adopting project identifies an Upstream Repository and Official
> Reporting Location:

- **Defined terms used:** Upstream Repository, Official Reporting Location

#### `guide.fork` · *Informational guide* ([LICENSE#L99-L99](LICENSE#L99-L99))

> * Fork that Upstream Repository.

- **Defined terms used:** Upstream Repository

#### `guide.change` · *Informational guide* ([LICENSE#L100-L100](LICENSE#L100-L100))

> * Make Your Covered Software changes in that public fork.

- **Defined terms used:** Your, Covered Software

#### `guide.submit` · *Informational guide* ([LICENSE#L101-L103](LICENSE#L101-L103))

> * Submit the complete covered delta through the designated public project
>   mechanism no later than the first Monetization Event.

- **Defined terms used:** Monetization Event

## Section 1 — Core Definitions (MPL Base)

> **Plain English:** Defines the core legal terms inherited from MPL-2.0 — including Covered Software, Modifications, Larger Work, Secondary Licenses (GPL/LGPL/AGPL), and who counts as 'You' (including >50% owned or controlled affiliates).

### `1` — 1. Definitions

#### `1.1` · *Model projection* ([LICENSE#L107-L110](LICENSE#L107-L110))

> 1.1. "Contributor"
>     means each individual or legal entity that creates, contributes to
>     the creation of, or owns Covered Software.

- **Defined terms used:** Contributor, Covered Software

#### `1.2` · *Model projection* ([LICENSE#L111-L114](LICENSE#L111-L114))

> 1.2. "Contributor Version"
>     means the combination of the Contributions of others (if any) used
>     by a Contributor and that particular Contributor's Contribution.

- **Defined terms used:** Contributor Version, Contribution, Contributor

#### `1.3` · *Model projection* ([LICENSE#L115-L117](LICENSE#L115-L117))

> 1.3. "Contribution"
>     means Covered Software of a particular Contributor.

- **Defined terms used:** Contribution, Covered Software, Contributor

#### `1.4` · *Model projection* ([LICENSE#L118-L125](LICENSE#L118-L125))

> 1.4. "Covered Software"
>     means Source Code Form to which the initial Contributor has attached
>     the notice in Exhibit A, the Executable Form of such Source Code
>     Form, and Modifications of such Source Code Form, in each case
>     including portions thereof. Source Code Form bearing an SPDX license
>     identifier that designates this License, or a version of this
>     License, is deemed to have the notice in Exhibit A attached.

- **Defined terms used:** Covered Software, Source Code Form, Contributor, Executable Form, Modifications, License

#### `1.5` · *Model projection* ([LICENSE#L126-L129](LICENSE#L126-L129))

> 1.5. "Incompatible With Secondary Licenses"
>     means that the initial Contributor has attached the notice described
>     in Exhibit B to the Covered Software.

- **Defined terms used:** Incompatible With Secondary Licenses, Contributor, Covered Software

#### `1.6` · *Model projection* ([LICENSE#L130-L132](LICENSE#L130-L132))

> 1.6. "Executable Form"
>     means any form of the work other than Source Code Form.

- **Defined terms used:** Executable Form, Source Code Form

#### `1.7` · *Model projection* ([LICENSE#L133-L136](LICENSE#L133-L136))

> 1.7. "Larger Work"
>     means a work that combines Covered Software with other material, in
>     a separate file or files, that is not Covered Software.

- **Defined terms used:** Larger Work, Covered Software

#### `1.8` · *Attorney-reviewed prose* ([LICENSE#L137-L140](LICENSE#L137-L140))

> 1.8. "License"
>     means this document, comprising Sections 1 through 11 and the
>     Exhibits, together as a single instrument.

- **Defined terms used:** License

#### `1.9` · *Model projection* ([LICENSE#L141-L145](LICENSE#L141-L145))

> 1.9. "Licensable"
>     means having the right to grant, to the maximum extent possible,
>     whether at the time of the initial grant or subsequently, any and
>     all of the rights conveyed by this License.

- **Defined terms used:** Licensable, License

#### `1.10` · *Model projection* ([LICENSE#L146-L148](LICENSE#L146-L148))

> 1.10. "Modifications"
>     means any of the following:

- **Defined terms used:** Modifications

#### `1.10(a)` · *Model projection* ([LICENSE#L149-L152](LICENSE#L149-L152))

>     (a) any file in Source Code Form that results from an addition to,
>         deletion from, or modification of the contents of Covered
>         Software; or

- **Defined terms used:** Source Code Form, Covered Software

#### `1.10(b)` · *Model projection* ([LICENSE#L153-L155](LICENSE#L153-L155))

>     (b) any new file in Source Code Form that contains any Covered
>         Software.

- **Defined terms used:** Source Code Form, Covered Software

#### `1.11` · *Model projection* ([LICENSE#L156-L163](LICENSE#L156-L163))

> 1.11. "Patent Claims" of a Contributor
>     means any patent claim(s), including without limitation, method,
>     process, and apparatus claims, in any patent Licensable by such
>     Contributor that would be infringed, but for the grant of the
>     License, by the making, using, selling, offering for sale, having
>     made, import, or transfer of either its Contributions or its
>     Contributor Version.

- **Defined terms used:** Patent Claims, Contributor, Licensable, License, Contribution, Contributor Version

#### `1.12` · *Model projection* ([LICENSE#L164-L169](LICENSE#L164-L169))

> 1.12. "Secondary License"
>     means either the GNU General Public License, Version 2.0, the GNU
>     Lesser General Public License, Version 2.1, the GNU Affero General
>     Public License, Version 3.0, or any later versions of those
>     licenses.

- **Defined terms used:** Secondary License, License

#### `1.13` · *Model projection* ([LICENSE#L170-L172](LICENSE#L170-L172))

> 1.13. "Source Code Form"
>     means the form of the work preferred for making modifications.

- **Defined terms used:** Source Code Form

#### `1.14` · *Model projection* ([LICENSE#L173-L177](LICENSE#L173-L177))

> 1.14. "You" (or "Your")
>     means an individual or a legal entity exercising rights under this
>     License. For legal entities, "You" includes any entity that
>     controls, is controlled by, or is under common control with You. For
>     purposes of this definition, "control" means

- **Defined terms used:** You, Your, License

#### `1.14(a)` · *Model projection* ([LICENSE#L177-L179](LICENSE#L177-L179))

> (a) the power, direct
>     or indirect, to cause the direction or management of such entity,
>     whether by contract or otherwise, or


#### `1.14(b)` · *Lean-verified logic* ([LICENSE#L179-L182](LICENSE#L179-L182))

> (b) ownership of more than
>     fifty percent (50%) of the outstanding shares or beneficial
>     ownership of such entity.

- **Lean-verified rules:** `control=greater` (`Grants.controls / controlAgreement`), `ownership=50` (`Grants.controls / controlAgreement`)

## Section 2 — License Grants & Conditions

> **Plain English:** Grants worldwide, royalty-free copyright and patent licenses effective when a Contributor first distributes a Contribution, excludes removed/third-party/combined patent claims, preserves fair use, and limits §§11.3 & 11.7(a) conditions to copyright (§2.1(a)).

### `2` — 2. License Grants and Conditions

### `2.1` — 2.1. Grants

#### `2.1.grant` · *Model projection* ([LICENSE#L188-L190](LICENSE#L188-L190))

> Each Contributor hereby grants You a world-wide, royalty-free,
> non-exclusive license:

- **Defined terms used:** Contributor, You

#### `2.1(a)` · *Model projection* ([LICENSE#L191-L196](LICENSE#L191-L196))

> (a) under intellectual property rights (other than patent or trademark)
>     Licensable by such Contributor to use, reproduce, make available,
>     modify, display, perform, distribute, and otherwise exploit its
>     Contributions, either on an unmodified basis, with Modifications, or
>     as part of a Larger Work; and

- **Defined terms used:** Licensable, Contributor, Contribution, Modifications, Larger Work

#### `2.1(b)` · *Model projection* ([LICENSE#L197-L200](LICENSE#L197-L200))

> (b) under Patent Claims of such Contributor to make, use, sell, offer
>     for sale, have made, import, and otherwise transfer either its
>     Contributions or its Contributor Version.

- **Defined terms used:** Patent Claims, Contributor, Contribution, Contributor Version

### `2.2` — 2.2. Effective Date

#### `2.2.date` · *Lean-verified logic* ([LICENSE#L203-L206](LICENSE#L203-L206))

> The licenses granted in Section 2.1 with respect to any Contribution
> become effective for each Contribution on the date the Contributor first
> distributes such Contribution.

- **Lean-verified rules:** `grant=inclusive` (`Grants.grantEffective / grantAgreement`)
- **Defined terms used:** Contribution, Contributor

### `2.3` — 2.3. Limitations on Grant Scope

#### `2.3.limits` · *Model projection* ([LICENSE#L209-L214](LICENSE#L209-L214))

> The licenses granted in this Section 2 are the only rights granted under
> this License. No additional rights or licenses will be implied from the
> distribution or licensing of Covered Software under this License.
> Notwithstanding Section 2.1(b) above, no patent license is granted by a
> Contributor:

- **Defined terms used:** License, Covered Software, Contributor

#### `2.3(a)` · *Lean-verified logic* ([LICENSE#L215-L217](LICENSE#L215-L217))

> (a) for any code that a Contributor has removed from Covered Software;
>     or

- **Lean-verified rules:** `patent_removed=removed` (`Grants.patentScope / patentScopeAgreement`)
- **Defined terms used:** Contributor, Covered Software

#### `2.3(b)` · *Model projection* ([LICENSE#L218-L218](LICENSE#L218-L218))

> (b) for infringements caused by:


#### `2.3(b)(i)` · *Model projection* ([LICENSE#L218-L219](LICENSE#L218-L219))

> (i) Your and any other third party's
>     modifications of Covered Software, or

- **Defined terms used:** Your, Covered Software

#### `2.3(b)(ii)` · *Lean-verified logic* ([LICENSE#L219-L222](LICENSE#L219-L222))

> (ii) the combination of its
>     Contributions with other software (except as part of its Contributor
>     Version); or

- **Lean-verified rules:** `patent_combo=except` (`Grants.patentScope / patentScopeAgreement`)
- **Defined terms used:** Contribution, Contributor Version

#### `2.3(c)` · *Lean-verified logic* ([LICENSE#L223-L225](LICENSE#L223-L225))

> (c) under Patent Claims infringed by Covered Software in the absence of
>     its Contributions.

- **Lean-verified rules:** `patent_absent=absent` (`Grants.patentScope / patentScopeAgreement`)
- **Defined terms used:** Patent Claims, Covered Software, Contribution

#### `2.3.marks` · *Model projection* ([LICENSE#L226-L230](LICENSE#L226-L230))

> This License does not grant any rights in the trademarks, service marks,
> or logos of any Contributor (except as may be necessary to comply with
> the notice requirements in Section 3.4). Trademark use is further
> addressed in Section 11.5.

- **Defined terms used:** License, Contributor

### `2.4` — 2.4. Subsequent Licenses

#### `2.4.scope` · *Model projection* ([LICENSE#L233-L237](LICENSE#L233-L237))

> No Contributor makes additional grants as a result of Your choice to
> distribute the Covered Software under a subsequent version of this
> License, if the initial Contributor has permitted that choice under
> Section 10.2.

- **Defined terms used:** Contributor, Your, Covered Software, License

### `2.5` — 2.5. Representation

#### `2.5.belief` · *Attorney-reviewed prose* ([LICENSE#L240-L243](LICENSE#L240-L243))

> Each Contributor represents that the Contributor believes its
> Contributions are its original creation(s) or it has sufficient rights
> to grant the rights to its Contributions conveyed by this License.

- **Defined terms used:** Contributor, Contribution, License

### `2.6` — 2.6. Fair Use

#### `2.6.rights` · *Model projection* ([LICENSE#L246-L249](LICENSE#L246-L249))

> This License is not intended to limit any rights You have under
> applicable copyright doctrines of fair use, fair dealing, or other
> equivalents.

- **Defined terms used:** License, You

### `2.7` — 2.7. Conditions

#### `2.7.conditions` · *Lean-verified logic* ([LICENSE#L252-L256](LICENSE#L252-L256))

> Sections 3.1, 3.2, 3.3, and 3.4 are conditions of the licenses granted
> in Section 2.1. Sections 11.3 and 11.7(a) are conditions of, and limitations
> on the scope of, the license granted in Section 2.1(a) only; neither is a
> condition of the patent license granted in Section 2.1(b).

- **Lean-verified rules:** `track=copyright` (`Grants.grantConditions / trackAgreement`)

## Section 3 — Distribution Responsibilities

> **Plain English:** Requires source distributions to stay under this License, requires executable/device shipments to provide timely source access at no more than delivery cost, permits proprietary Larger Works and GPL-family Secondary Licenses, and protects notices.

### `3` — 3. Responsibilities

### `3.1` — 3.1. Distribution of Source Form

#### `3.1.source` · *Lean-verified logic* ([LICENSE#L262-L270](LICENSE#L262-L270))

> All distribution of Covered Software in Source Code Form, including any
> Modifications that You create or to which You contribute, must be under
> the terms of this License. You must inform recipients that the Source
> Code Form of the Covered Software is governed by the terms of this
> License, and how they can obtain a copy of this License. You may not
> attempt to alter or restrict the recipients' rights in the Source Code
> Form, except that You must pass on this License in full, including
> Section 11.

- **Lean-verified rules:** `source_restrict=may_not` (`Distribution.sourceTerms / sourceTermsAgreement`)
- **Defined terms used:** Covered Software, Source Code Form, Modifications, You, License

### `3.2` — 3.2. Distribution of Executable Form

#### `3.2.trigger` · *Model projection* ([LICENSE#L273-L274](LICENSE#L273-L274))

> If You distribute Covered Software in Executable Form then:

- **Defined terms used:** You, Covered Software, Executable Form

#### `3.2(a)` · *Lean-verified logic* ([LICENSE#L275-L280](LICENSE#L275-L280))

> (a) such Covered Software must also be made available in Source Code
>     Form, as described in Section 3.1, and You must inform recipients of
>     the Executable Form how they can obtain a copy of such Source Code
>     Form by reasonable means in a timely manner, at a charge no more
>     than the cost of distribution to the recipient; and

- **Lean-verified rules:** `source=3.1` (`Distribution.executableTerms / deliveryAgreement`), `charge=inclusive` (`Distribution.executableTerms / deliveryAgreement`)
- **Defined terms used:** Covered Software, Source Code Form, You, Executable Form

#### `3.2(b)` · *Lean-verified logic* ([LICENSE#L281-L285](LICENSE#L281-L285))

> (b) You may distribute such Executable Form under the terms of this
>     License, or sublicense it under different terms, provided that the
>     license for the Executable Form does not attempt to limit or alter
>     the recipients' rights in the Source Code Form under this License.

- **Lean-verified rules:** `exec_rights=prohibit` (`Distribution.executableTerms / execRightsAgreement`)
- **Defined terms used:** You, Executable Form, License, Source Code Form

### `3.3` — 3.3. Distribution of a Larger Work

#### `3.3.larger` · *Model projection* ([LICENSE#L288-L298](LICENSE#L288-L298))

> You may create and distribute a Larger Work under terms of Your choice,
> provided that You also comply with the requirements of this License for
> the Covered Software. If the Larger Work is a combination of Covered
> Software with a work governed by one or more Secondary Licenses, and the
> Covered Software is not Incompatible With Secondary Licenses, this License
> permits You to additionally distribute such Covered Software under the terms
> of such Secondary License or Licenses, so that a recipient of the Larger Work
> may, at its option, further distribute the Covered Software under the terms of
> either this License or such Secondary License or Licenses. Section 11.6
> controls conflicts following that election.

- **Defined terms used:** You, Larger Work, Your, License, Covered Software, Secondary License, Incompatible With Secondary Licenses

### `3.4` — 3.4. Notices

#### `3.4.notices` · *Lean-verified logic* ([LICENSE#L301-L309](LICENSE#L301-L309))

> You may not remove or alter the substance of any license notices
> (including copyright notices, patent notices, disclaimers of warranty,
> or limitations of liability) contained within the Source Code Form of
> the Covered Software, except that You may alter any license notices to
> the extent required to remedy known factual inaccuracies. A source-file line
> pointing to the AI Coding Agent Notice may be relocated or removed if the
> complete notice required by Section 11.7(a) remains included with the Covered
> Software.

- **Lean-verified rules:** `notice_alter=may_not` (`Distribution.noticeChange / noticeChangeAgreement`)
- **Defined terms used:** You, Source Code Form, Covered Software

### `3.5` — 3.5. Application of Additional Terms

#### `3.5.terms` · *Model projection* ([LICENSE#L312-L325](LICENSE#L312-L325))

> You may choose to offer, and to charge a fee for, warranty, support,
> indemnity or liability obligations to one or more recipients of Covered
> Software. However, You may do so only on Your own behalf, and not on
> behalf of any Contributor. You must make it absolutely clear that any
> such warranty, support, indemnity, or liability obligation is offered by
> You alone, and You hereby agree to indemnify every Contributor for any
> liability incurred by such Contributor as a result of warranty, support,
> indemnity or liability terms You offer. You may include additional
> disclaimers of warranty and limitations of liability specific to any
> jurisdiction. This Section 3.5 does not authorize the imposition of
> additional license terms on any recipient; the Reciprocal Terms
> in Section 11 are part of this License itself, not terms offered under
> this Section.

- **Defined terms used:** You, Covered Software, Your, Contributor, License

## Section 4 — Statutory Impossibility

> **Plain English:** Handles binding laws, court orders, or regulations that make full compliance impossible (comply as far as possible and document limitations). Private NDAs never qualify.

### `4` — 4. Inability to Comply Due to Statute or Regulation

#### `4.trigger` · *Human-supplied fact / review* ([LICENSE#L329-L332](LICENSE#L329-L332))

> If it is impossible for You to comply with any of the terms of this
> License with respect to some or all of the Covered Software due to
> statute, judicial order, or regulation (including a binding
> export-control determination) then You must:

- **Defined terms used:** You, License, Covered Software

#### `4(a)` · *Human-supplied fact / review* ([LICENSE#L332-L333](LICENSE#L332-L333))

> (a) comply with the terms
> of this License to the maximum extent possible; and

- **Defined terms used:** License

#### `4(b)` · *Lean-verified logic* ([LICENSE#L333-L342](LICENSE#L333-L342))

> (b) describe the
> limitations and the code they affect. Such description must be placed in
> a text file included with all distributions of the Covered Software
> under this License. Except to the extent prohibited by statute or
> regulation, such description must be sufficiently detailed for a
> recipient of ordinary skill to be able to understand it. A private
> contractual obligation of confidentiality is not a statute, judicial
> order, or regulation for the purposes of this Section; see Section
> 11.3(g) for the separate-permission alternative.

- **Lean-verified rules:** `impossibility_nda=is_not` (`Distribution.impossibility / impossibilityAgreement`)
- **Defined terms used:** Covered Software, License

## Section 5 — Termination & Reinstatement

> **Plain English:** Terminates rights on breach, allows provisional/ongoing reinstatement for a first non-willful violation (60-day notice / 30-day cure), requires express writing after repeat or willful violations, terminates grants on offensive patent suits, and protects existing end-user grants.

### `5` — 5. Termination

#### `5.1` · *Human-supplied fact / review* ([LICENSE#L346-L350](LICENSE#L346-L350))

> 5.1. The rights granted under this License will terminate automatically if You
> fail to comply with any of its terms. For a first, non-willful non-compliance
> with respect to a particular Contributor, Your rights from that Contributor
> are reinstated provisionally when You become compliant. That reinstatement
> becomes ongoing if

- **Defined terms used:** License, You, Contributor, Your

#### `5.1(a)` · *Lean-verified logic* ([LICENSE#L350-L352](LICENSE#L350-L352))

> (a) the Contributor does not notify You of the non-
> compliance by reasonable means within sixty (60) days after You become
> compliant, or

- **Lean-verified rules:** `notice=60` (`Remedies.firstCure / cureAgreement`)
- **Defined terms used:** Contributor, You

#### `5.1(b)` · *Lean-verified logic* ([LICENSE#L352-L360](LICENSE#L352-L360))

> (b) the Contributor notifies You and You become compliant within
> thirty (30) days after receiving the notice. If You were already compliant
> when notice arrived, the thirty-day requirement is satisfied. After a repeat
> violation following such notice, or after a willful violation, Your rights
> remain terminated unless the affected Contributor expressly reinstates them
> in writing. Reinstatement is prospective only and does not release liability
> or remedies for acts that occurred while Your rights were terminated; see
> Section 11.3(f).

- **Lean-verified rules:** `cure=30` (`Remedies.firstCure / cureAgreement`), `repeat_writing=unless` (`Remedies.cureStatus / cureStatusAgreement`)
- **Defined terms used:** Contributor, You, Your

#### `5.2` · *Lean-verified logic* ([LICENSE#L361-L367](LICENSE#L361-L367))

> 5.2. If You initiate litigation against any entity by asserting a patent
> infringement claim (excluding declaratory judgment actions,
> counter-claims, and cross-claims) alleging that a Contributor Version
> directly or indirectly infringes any patent, then the rights granted to
> You by any and all Contributors for the Covered Software under Section
> 2.1 of this License shall terminate.

- **Lean-verified rules:** `patent_defenses=excluding` (`Remedies.patentTermination / patentTerminationAgreement`), `patent_scope_term=all` (`Remedies.contributorStatus / contributorStatusAgreement`)
- **Defined terms used:** You, Contributor Version, Contributor, Covered Software, License

#### `5.3` · *Lean-verified logic* ([LICENSE#L368-L372](LICENSE#L368-L372))

> 5.3. In the event of termination under Sections 5.1 or 5.2 above, all
> end user license agreements (excluding distributors and resellers) which
> have been validly granted by You or Your distributors under this License
> prior to termination shall survive termination.

- **Lean-verified rules:** `survival=strict` (`Remedies.survives / survivalAgreement`)
- **Defined terms used:** You, Your, License

## Section 6 — Disclaimer of Warranty

> **Plain English:** Standard 'AS IS' warranty disclaimer (reviewed legal prose; enforceability varies by law).

#### `6` · *Attorney-reviewed prose* ([LICENSE#L373-L391](LICENSE#L373-L391))

> ************************************************************************
> *                                                                      *
> *  6. Disclaimer of Warranty                                           *
> *  -------------------------                                           *
> *                                                                      *
> *  Covered Software is provided under this License on an "as is"       *
> *  basis, without warranty of any kind, either expressed, implied, or  *
> *  statutory, including, without limitation, warranties that the       *
> *  Covered Software is free of defects, merchantable, fit for a        *
> *  particular purpose or non-infringing. The entire risk as to the     *
> *  quality and performance of the Covered Software is with You.        *
> *  Should any Covered Software prove defective in any respect, You     *
> *  (not any Contributor) assume the cost of any necessary servicing,   *
> *  repair, or correction. This disclaimer of warranty constitutes an   *
> *  essential part of this License. No use of any Covered Software is   *
> *  authorized under this License except under this disclaimer.         *
> *                                                                      *
> ************************************************************************

- **Defined terms used:** Covered Software, License, You, Contributor

## Section 7 — Limitation of Liability

> **Plain English:** Standard limitation of consequential/commercial liability (reviewed legal prose).

#### `7` · *Attorney-reviewed prose* ([LICENSE#L392-L414](LICENSE#L392-L414))

> ************************************************************************
> *                                                                      *
> *  7. Limitation of Liability                                          *
> *  --------------------------                                          *
> *                                                                      *
> *  Under no circumstances and under no legal theory, whether tort      *
> *  (including negligence), contract, or otherwise, shall any           *
> *  Contributor, or anyone who distributes Covered Software as          *
> *  permitted above, be liable to You for any direct, indirect,         *
> *  special, incidental, or consequential damages of any character      *
> *  including, without limitation, damages for lost profits, loss of    *
> *  goodwill, work stoppage, computer failure or malfunction, or any    *
> *  and all other commercial damages or losses, even if such party      *
> *  shall have been informed of the possibility of such damages. This   *
> *  limitation of liability shall not apply to liability for death or   *
> *  personal injury resulting from such party's negligence to the       *
> *  extent applicable law prohibits such limitation. Some               *
> *  jurisdictions do not allow the exclusion or limitation of           *
> *  incidental or consequential damages, so this exclusion and          *
> *  limitation may not apply to You.                                    *
> *                                                                      *
> ************************************************************************

- **Defined terms used:** Contributor, Covered Software, You

## Section 8 — Litigation & Venue

> **Plain English:** Litigation belongs in the defendant's principal-place jurisdiction (reviewed legal prose).

### `8` — 8. Litigation

#### `8.venue` · *Attorney-reviewed prose* ([LICENSE#L418-L424](LICENSE#L418-L424))

> Any litigation relating to this License may be brought only in the
> courts of a jurisdiction where the defendant maintains its principal
> place of business and such litigation shall be governed by laws of that
> jurisdiction, without reference to its conflict-of-law provisions.
> Nothing in this Section shall prevent a party's ability to bring
> cross-claims or counter-claims.

- **Defined terms used:** License

## Section 9 — Miscellaneous

> **Plain English:** Entire agreement, Exhibit C integration, severability, and no contra proferentem.

### `9` — 9. Miscellaneous

#### `9.agreement` · *Attorney-reviewed prose* ([LICENSE#L428-L438](LICENSE#L428-L438))

> This License, including the Reciprocal Terms and Exhibits A through C,
> represents the complete agreement concerning the subject matter hereof.
> Exhibit C is part of this agreement. Its required-inclusion rule is stated in
> Section 11.7(a); its instructions to automated agents do not create an
> additional grant condition beyond that Section. If any provision of this
> License is held to be unenforceable, such provision shall be reformed
> only to the extent necessary to make it enforceable. Any law or
> regulation which provides that the language of a contract shall be
> construed against the drafter shall not be used to construe this
> License against a Contributor.

- **Defined terms used:** License, Contributor

## Section 10 — Versions of the License

> **Plain English:** Defines canonical versions published here, defaults omitted Exhibit A version lines to this version only, restricts modified copies from reusing the name, and requires carrying Exhibit B forward when attached.

### `10` — 10. Versions of the License

### `10.1` — 10.1. Canonical Versions

#### `10.1.canonical` · *Model projection* ([LICENSE#L444-L452](LICENSE#L444-L452))

> Canonical versions of this License are published in the license-text
> repository at https://github.com/FastLED/license. Each version will be
> given a distinguishing version number. The maintainers of that repository
> perform a text-publication and versioning role only. That role does not, by
> itself, make any maintainer a Contributor, copyright owner, licensor,
> separate-permission grantor, beneficiary, or enforcement claimant for Covered
> Software. An adopting project need not identify an owner of this License
> text.

- **Defined terms used:** License, Contributor, Covered Software

### `10.2` — 10.2. Effect of New Versions

#### `10.2.versions` · *Lean-verified logic* ([LICENSE#L455-L464](LICENSE#L455-L464))

> The initial Contributor must state, in or with the Exhibit A notice, whether
> the Covered Software is offered under this version only or under this version
> or any later canonical version. If the statement is omitted, the offer is
> under this version only. If the initial Contributor permits later versions,
> You may distribute the Covered Software under the terms of the version under
> which You originally received it or any subsequent canonical version
> published in the license-text repository identified in Section 10.1. A later
> version does not retroactively alter a grant already made under an earlier
> version.

- **Lean-verified rules:** `omitted=received` (`Grants.versionAllowed / versionAgreement`)
- **Defined terms used:** Contributor, Covered Software, You

### `10.3` — 10.3. Modified Versions

#### `10.3.text` · *Attorney-reviewed prose* ([LICENSE#L467-L475](LICENSE#L467-L475))

> Permission is granted to copy and distribute verbatim copies of this License.
> Changing this License document is not permitted under this License. Separately
> authored terms must use a different name and must not state or imply that they
> are a canonical FastLED Reciprocal License or were published by the repository
> identified in Section 10.1. This restriction does not prevent anyone from
> using the unmodified Mozilla Public License under its terms, independently
> drafting another license, or using ideas and other material not protected by
> copyright.

- **Defined terms used:** License

### `10.4` — 10.4. Distributing Source Code Form that is Incompatible With Secondary

#### `10.4.incompatible` · *Lean-verified logic* ([LICENSE#L479-L482](LICENSE#L479-L482))

> If You choose to distribute Source Code Form that is Incompatible With
> Secondary Licenses under the terms of this version of the License, the
> notice described in Exhibit B of this License must be attached.

- **Lean-verified rules:** `incompat_attach=must` (`Grants.incompatibilityNotice / incompatNoticeAgreement`)
- **Defined terms used:** You, Source Code Form, Incompatible With Secondary Licenses, License

## Section 11 — Reciprocal Terms

> **Plain English:** 

### `11` — 11. Reciprocal Terms

### `11.1` — 11.1. Additional Definitions

#### `11.1.terms` · *Model projection* ([LICENSE#L488-L490](LICENSE#L488-L490))

> Capitalized terms used in this Section 11 and not defined here have the
> meanings given in Section 1.


#### `11.1.upstream` · *Model projection* ([LICENSE#L491-L497](LICENSE#L491-L497))

> "Upstream Repository" means a public version-control repository, if any,
> that the initial Contributor identifies in or with the Exhibit A notice as
> the upstream repository for the Covered Software. An adopting project may
> identify a successor location in that repository. This definition does not
> give the repository maintainers any ownership, licensing, or enforcement
> authority they do not otherwise possess.

- **Defined terms used:** Upstream Repository, Contributor, Covered Software

#### `11.1.official` · *Model projection* ([LICENSE#L498-L504](LICENSE#L498-L504))

> "Official Reporting Location" means the public pull-request or issue-reporting
> location, if any, that the initial Contributor identifies in or with the
> Exhibit A notice for submission of Modifications. An adopting project may
> identify a successor location through the Upstream Repository. This definition
> does not give the location or its maintainers any ownership, licensing, or
> enforcement authority they do not otherwise possess.

- **Defined terms used:** Official Reporting Location, Contributor, Modifications, Upstream Repository

#### `11.1.modified` · *Model projection* ([LICENSE#L505-L511](LICENSE#L505-L511))

> "Modified Covered Software" means Covered Software containing
> Modifications as defined in Section 1.10. It does not include separate
> files of a Larger Work that do not contain or derive from Covered Software.
> Each distinct version or state is a separate body of Modified Covered
> Software for the purposes of Section 11.3; publication of one version does
> not satisfy Section 11.3 for another version.

- **Defined terms used:** Modified Covered Software, Covered Software, Modifications, Larger Work

#### `11.1.source` · *Model projection* ([LICENSE#L512-L522](LICENSE#L512-L522))

> "Compliance Source" means the complete Source Code Form of Modified Covered
> Software, together with the scripts, configuration templates, build
> instructions, and identities and versions of dependencies reasonably necessary
> to reconstruct and build the covered portion. Compliance Source does not
> include independent files of a Larger Work, credentials, private keys,
> personal data, security secrets, or third-party material that You do not have
> the right to publish. An exclusion does not permit omission or redaction of
> Covered Software. Excluded dependencies must still be accurately identified,
> and confidential or separately licensed material must be separated from
> Covered Software or separately authorized.

- **Defined terms used:** Compliance Source, Source Code Form, Modified Covered Software, Larger Work, You, Covered Software

#### `11.1.material` · *Human-supplied fact / review* ([LICENSE#L523-L530](LICENSE#L523-L530))

> "Materially Enables" means that Modified Covered Software performs a
> substantial and non-incidental role in developing, producing, operating, or
> delivering a product, device, software offering, service, access arrangement,
> or contracted deliverable. It includes a modified tool used to develop or
> produce a later monetized offering even if use of the tool stops before the
> offering is sold. It excludes trivial administrative, background, or merely
> incidental use.

- **Defined terms used:** Materially Enables, Modified Covered Software

#### `11.1.event` · *Model projection* ([LICENSE#L531-L535](LICENSE#L531-L535))

> "Monetization Event" means an event in which You, or a person acting under
> Your authority, receive or become entitled to monetary or other valuable
> consideration from any of the following involving a version of Modified
> Covered Software that You created, commissioned, or control:

- **Defined terms used:** Monetization Event, You, Your, Modified Covered Software

#### `11.1(a)` · *Model projection* ([LICENSE#L536-L539](LICENSE#L536-L539))

> (a) selling, licensing, leasing, renting, or otherwise transferring that
>     version or a product, device, software offering, or other deliverable
>     embodying that version;


#### `11.1(b)` · *Lean-verified logic* ([LICENSE#L540-L543](LICENSE#L540-L543))

> (b) providing a paid, sponsored, advertising-supported, customer-facing,
>     hosted, or network service that the version Materially Enables, whether or
>     not a copy is transferred to a customer;

- **Lean-verified rules:** `service_material=material` (`Reciprocity.trigger / triggerAgreement`)
- **Defined terms used:** Materially Enables

#### `11.1(c)` · *Lean-verified logic* ([LICENSE#L544-L547](LICENSE#L544-L547))

> (c) using the version privately or internally where it Materially Enables the
>     development, production, operation, or delivery of a monetized product,
>     device, service, or deliverable; or

- **Lean-verified rules:** `internal_material=material` (`Reciprocity.trigger / triggerAgreement`)
- **Defined terms used:** Materially Enables

#### `11.1(d)` · *Lean-verified logic* ([LICENSE#L548-L550](LICENSE#L548-L550))

> (d) receiving funding tied to a specific product, service, deliverable, or
>     access arrangement that the version Materially Enables.

- **Lean-verified rules:** `funding_material=material` (`Reciprocity.trigger / triggerAgreement`)
- **Defined terms used:** Materially Enables

#### `11.1.exclusions` · *Lean-verified logic* ([LICENSE#L551-L553](LICENSE#L551-L553))

> The amount of consideration does not matter. The following are not
> Monetization Events:

- **Lean-verified rules:** `exclusions_polarity=are_not` (`Reciprocity.trigger / triggerAgreement`)
- **Defined terms used:** Monetization Event

#### `11.1(i)` · *Human-supplied fact / review* ([LICENSE#L554-L556](LICENSE#L554-L556))

> (i)   private, non-monetized development, experimentation, or internal
>       evaluation;


#### `11.1(ii)` · *Human-supplied fact / review* ([LICENSE#L557-L565](LICENSE#L557-L565))

> (ii)  bona fide teaching, learning, scholarship, academic research,
>       classroom demonstration, or public discussion, review, or depiction of
>       the software in social media or other media, even when an institution
>       charges tuition, participants receive salaries, or the activity receives
>       general sponsorship or advertising revenue, provided the activity does
>       not sell or provide for consideration usable Modified Covered Software,
>       access to it, or a non-educational commercial product, service, or
>       deliverable that it Materially Enables; and

- **Defined terms used:** Modified Covered Software, Materially Enables

#### `11.1(iii)` · *Human-supplied fact / review* ([LICENSE#L566-L568](LICENSE#L566-L568))

> (iii) unrestricted donations, scholarships, or general grants that are not
>       tied to a specific product, service, deliverable, or access arrangement.


#### `11.1.transfers` · *Human-supplied fact / review* ([LICENSE#L569-L576](LICENSE#L569-L576))

> A transfer between entities that together constitute You under Section 1.14,
> or to a contractor acting exclusively on Your behalf, is not by itself a
> Monetization Event, but the later monetized activity it supports may be. A
> downstream resale by a distributor, retailer, or reseller that neither
> created, commissioned, nor controls the Modifications does not create a new
> Section 11.3 obligation by itself; Sections 3.1 and 3.2 continue to govern any
> distribution that occurs.

- **Defined terms used:** You, Your, Monetization Event, Modifications

#### `11.1.public` · *Model projection* ([LICENSE#L577-L582](LICENSE#L577-L582))

> "Publicly Available" means accessible at a stable URL, without payment,
> login, invitation, allow-listing, approval step, or any other special
> access requirement, in a form that is readable and, for repositories,
> cloneable by standard tools, and forkable where the hosting platform
> supports forking.

- **Defined terms used:** Publicly Available

### `11.2` — 11.2. Proprietary Larger Works

#### `11.2.boundary` · *Human-supplied fact / review* ([LICENSE#L585-L596](LICENSE#L585-L596))

> For clarity, independent application code, scripts, firmware logic,
> products, plugins, and other works that merely call Covered Software APIs are
> separate files of a Larger Work. They do not become Covered Software
> solely through use, compilation, static or dynamic linking, embedding,
> distribution, deployment, or sale. Such Larger Work material may remain
> proprietary, subject to compliance with this License for the Covered
> Software itself. However, a file that contains Covered Software —
> including by textual inclusion, amalgamation, macro expansion, or
> copying — is a Modification under Section 1.10(b) regardless of this
> Section, and the Executable Form of Covered Software is itself Covered
> Software under Section 1.4.

- **Defined terms used:** Covered Software, Larger Work, License, Modifications, Executable Form

### `11.3` — 11.3. Public Availability Condition

#### `11.3(a)` · *Lean-verified logic* ([LICENSE#L599-L611](LICENSE#L599-L611))

> (a) Condition. You may use, reproduce, modify, or distribute a version of
>     Modified Covered Software in connection with a Monetization Event only if,
>     on or before the date of the earliest Monetization Event for that version
>     (measured in the time zone of Your principal place of business), its
>     complete Compliance Source is Publicly Available through a mechanism in
>     Section 11.3(c). This is a condition of the copyright permission granted
>     for those acts, applies separately to each version involved in a
>     Monetization Event, and does not claim an exclusive copyright right over
>     conduct that applicable law permits without a license. The private,
>     non-monetized development period is the time in which to establish
>     compliance. Section 11.3(f) governs a Monetization Event that precedes
>     publication.

- **Lean-verified rules:** `cond_polarity=only_if` (`Reciprocity.assess / conditionNecessityAgreement`), `boundary=inclusive` (`Reciprocity.assess / initialAgreement`), `choice=earliest` (`Reciprocity.assess / initialAgreement`), `route=11.3(c)` (`Reciprocity.assess / initialAgreement`)
- **Defined terms used:** You, Modified Covered Software, Monetization Event, Your, Compliance Source, Publicly Available

#### `11.3(b)` · *Model projection* ([LICENSE#L612-L619](LICENSE#L612-L619))

> (b) Standing compliance. If You develop Modified Covered Software in a
>     repository that is Publicly Available at all times from the start of
>     development through the date of a Monetization Event, and that
>     repository identifies the exact upstream source, commit, or release from
>     which the work is derived, You satisfy this Section for every
>     version whose complete Compliance Source is contained in that repository
>     as of that date, subject to the upstream-first rule in Section 11.3(c).

- **Defined terms used:** You, Modified Covered Software, Publicly Available, Monetization Event, Compliance Source

#### `11.3(c)` · *Model projection* ([LICENSE#L620-L623](LICENSE#L620-L623))

> (c) Upstream-first mechanisms. If a usable Upstream Repository or Official
>     Reporting Location has been identified, You must use at least one of the
>     following official-project mechanisms:

- **Defined terms used:** Upstream Repository, Official Reporting Location, You

#### `11.3(c)(i)` · *Model projection* ([LICENSE#L624-L628](LICENSE#L624-L628))

>     (i)  Public pull request. Submitting a public pull request to the Upstream
>          Repository that independently preserves the complete Compliance
>          Source or a complete reconstructable delta against an exact upstream
>          commit.

- **Defined terms used:** Upstream Repository, Compliance Source

#### `11.3(c)(ii)` · *Lean-verified logic* ([LICENSE#L629-L632](LICENSE#L629-L632))

>     (ii) Public fork. Publishing the complete Compliance Source in a Publicly
>          Available fork of the Upstream Repository that identifies the exact
>          upstream commit or release from which it was derived.

- **Lean-verified rules:** `fork=exact` (`Reciprocity.qualifies / forkAgreement`)
- **Defined terms used:** Compliance Source, Publicly Available, Upstream Repository

#### `11.3(c)(iii)` · *Lean-verified logic* ([LICENSE#L633-L638](LICENSE#L633-L638))

>     (iii) Public patch report. Publishing at the Official Reporting Location a
>          public report that identifies the exact upstream commit or release
>          used as the base and contains a complete patch or unified diff,
>          together with a short description of the Modifications. The base and
>          patch must reconstruct the complete Compliance Source deterministically.

- **Lean-verified rules:** `patch_desc=required` (`Reciprocity.qualifies / qualifiesAgreement`)
- **Defined terms used:** Official Reporting Location, Modifications, Compliance Source

#### `11.3(c).fallback` · *Lean-verified logic* ([LICENSE#L639-L643](LICENSE#L639-L643))

>     If no usable Upstream Repository or Official Reporting Location is
>     available, You may instead publish the same material at another Publicly
>     Available location. Convenience alone does not permit bypassing an
>     available official-project mechanism.

- **Lean-verified rules:** `fallback_guard=forbids` (`Reciprocity.qualifies / qualifiesAgreement`)
- **Defined terms used:** Upstream Repository, Official Reporting Location, You, Publicly Available

#### `11.3(d)` · *Lean-verified logic* ([LICENSE#L644-L654](LICENSE#L644-L654))

> (d) Continuing availability. You must not intentionally withdraw, delete, or
>     render inaccessible Compliance Source published under this Section. The
>     obligation is satisfied while the complete material remains Publicly
>     Available in an official upstream commit, pull request, or report, whether
>     the pull request or report is open or closed. You may remove a public fork
>     after submitting a pull request only if the pull request independently
>     preserves the complete reconstructable material. You may also remove a
>     fork after all Modifications are merged into the Upstream Repository. If
>     only part of the Modifications is merged, the unmerged delta must remain
>     Publicly Available through another compliant mechanism.

- **Lean-verified rules:** `withdraw_prohibit=must_not` (`Reciprocity.continuity / withdrawalAgreement`)
- **Defined terms used:** You, Compliance Source, Publicly Available, Modifications, Upstream Repository

#### `11.3(e)` · *Lean-verified logic* ([LICENSE#L655-L667](LICENSE#L655-L667))

> (e) Third-party interference. If a submission made under Section 11.3(c) is
>     blocked, removed, or rendered inaccessible by a person other than You, is
>     rejected in a manner that prevents the complete material from remaining
>     Publicly Available, or if the official location or its hosting platform
>     becomes unavailable for reasons outside Your control, You remain compliant
>     if You republish the same complete material at another Publicly Available
>     location within thirty (30) days after becoming aware of the interference
>     or unavailability. Rejection or closure does not require republication
>     while the complete material remains Publicly Available. There is no breach
>     during that outside-control window. No act or omission of the license-text
>     repository, an Upstream Repository, an Official Reporting Location, or
>     their maintainers places You in breach by itself.

- **Lean-verified rules:** `interference=30` (`Reciprocity.continuity / availabilityAgreement`)
- **Defined terms used:** You, Publicly Available, Your, Upstream Repository, Official Reporting Location

#### `11.3(f)` · *Model projection* ([LICENSE#L668-L674](LICENSE#L668-L674))

> (f) Timing and consequences. Section 5.1 applies to any failure to
>     satisfy this Section. Publication after the date of a Monetization Event
>     does not retroactively authorize any licensed act that occurred in
>     connection with that event while this Section was unsatisfied. Later
>     publication restores rights only prospectively, subject to Section 5.1;
>     it does not release claims or remedies for earlier unlicensed acts.

- **Defined terms used:** Monetization Event

#### `11.3(g)` · *Lean-verified logic* ([LICENSE#L675-L680](LICENSE#L675-L680))

> (g) Separate permission. This Section does not apply to acts separately
>     authorized in writing by every rightsholder whose permission is necessary
>     for those acts, or by a person or entity authorized to grant that
>     permission. No rightsholder is required to offer separate permission, and
>     publishing or maintaining this License text supplies no such authority.

- **Lean-verified rules:** `holders=all` (`Reciprocity.underAuthority / permissionAgreement`), `delegated=yes` (`Reciprocity.underAuthority / permissionAgreement`)
- **Defined terms used:** License

#### `11.3(h)` · *Model projection* ([LICENSE#L681-L689](LICENSE#L681-L689))

> (h) Relationship to Sections 3.1 and 3.2. This Section is in addition
>     to, and does not replace, Your obligations under Sections 3.1 and
>     3.2. Publication under Section 11.3(c)(i) satisfies Section 3.2(a)
>     with respect to Modified Covered Software only if the pull request
>     provides the Source Code Form required by Section 3.2(a) and You inform
>     recipients of its location. A public fork or patch satisfies Section
>     3.2(a) only when the disclosed material and recipient notice independently
>     meet that Section.

- **Defined terms used:** Your, Modified Covered Software, Source Code Form, You

### `11.4` — 11.4. No Relicensing of Earlier Releases

#### `11.4.earlier` · *Model projection* ([LICENSE#L692-L697](LICENSE#L692-L697))

> These terms apply only where a person with sufficient rights validly offers
> Covered Software under this License. They do not withdraw, terminate, or
> alter rights previously granted under another license to earlier versions of
> the same software. Those releases remain available under their original
> terms.

- **Defined terms used:** Covered Software, License

### `11.5` — 11.5. Trademarks

#### `11.5.marks` · *Attorney-reviewed prose* ([LICENSE#L700-L702](LICENSE#L700-L702))

> This License does not grant permission to use the trade names,
> trademarks, service marks, product names, or logos of any Contributor,
> project, or repository, except

- **Defined terms used:** License, Contributor

#### `11.5(a)` · *Attorney-reviewed prose* ([LICENSE#L702-L703](LICENSE#L702-L703))

> (a) as required to
> reproduce the notices described in Section 3.4 and Exhibit A, and


#### `11.5(b)` · *Attorney-reviewed prose* ([LICENSE#L703-L711](LICENSE#L703-L711))

> (b)
> for the truthful, non-misleading, nominative use necessary to state
> that a work is derived from or compatible with Covered Software, to identify
> the upstream source, commit, or release from which a publication under
> Section 11.3 is derived, or to name a fork in the manner customary on the
> hosting platform. The License name may be used accurately to identify these
> terms. These allowances do not themselves grant, imply, or estop the
> assertion of other trademark rights.

- **Defined terms used:** Covered Software, License

### `11.6` — 11.6. Secondary Licenses

#### `11.6.election` · *Lean-verified logic* ([LICENSE#L714-L724](LICENSE#L714-L724))

> Covered Software is compatible with Secondary Licenses unless the initial
> Contributor attaches the notice in Exhibit B. When Section 3.3 permits a
> recipient to elect a Secondary License, the elected Secondary License controls
> the recipient's distribution of that copy wherever its terms conflict with
> this License. A restriction in this License that the elected Secondary License
> does not permit does not survive that election. The recipient must preserve
> this License document and applicable provenance, copyright, attribution, and
> legal notices with the Covered Software to the extent the elected Secondary
> License permits. This Section grants no rights that a Contributor does not
> have authority to grant.

- **Lean-verified rules:** `election=conflict` (`Reciprocity.displaced / electionAgreement`)
- **Defined terms used:** Covered Software, Secondary License, Contributor, License

### `11.7` — 11.7. AI Coding Agent Notice

#### `11.7(a)` · *Lean-verified logic* ([LICENSE#L727-L735](LICENSE#L727-L735))

> (a) Required inclusion. The generic AI Coding Agent Notice in Exhibit C is
> part of this License. The initial Contributor must include a complete copy
>     in the project containing the Covered Software, preferably as
>     `LICENSE-AI-AGENT-INSTRUCTIONS.md` at the repository root. You must keep a
>     complete copy with every distribution of Covered Software in Source Code
>     Form and with every source distribution or source-location mechanism used
>     to satisfy Section 3.2 or 11.3. This inclusion requirement is a condition
>     of the copyright license as stated in Section 2.7.

- **Lean-verified rules:** `inclusion=required` (`Notice.noticeDuty / dutyAgreement`)
- **Defined terms used:** License, Contributor, Covered Software, You, Source Code Form

#### `11.7(b)` · *Lean-verified logic* ([LICENSE#L736-L743](LICENSE#L736-L743))

> (b) Agent-directed effect. Exhibit C supplies generic operating guidance to
>     automated coding agents and their operators. An automated agent is not
>     treated as a Contributor, contracting party, or enforcement target merely
>     because it reads the notice. The instructions in Exhibit C do not create
>     additional license conditions, damages, or remedies beyond the human or
>     legal entity's duty to include the notice under Section 11.7(a) and the
>     otherwise applicable terms of this License.

- **Lean-verified rules:** `agent=guidance` (`Notice.noticeDuty / dutyAgreement`)
- **Defined terms used:** Contributor, License

#### `11.7(c)` · *Model projection* ([LICENSE#L744-L749](LICENSE#L744-L749))

> (c) Project-specific information. Exhibit C obtains any project-specific
>     repository location from the Upstream Repository identified under Section
>     11.1 and Exhibit A. An adopter may publish additional project contact or
>     reporting information in a separate companion file, but must keep the
>     complete generic notice unchanged.

- **Defined terms used:** Upstream Repository

## Exhibit A — Source Code Form License Notice

> **Plain English:** Standard header/notice template for attaching this License, version rule, and upstream URLs.

#### `A` · *Model projection* ([LICENSE#L750-L752](LICENSE#L750-L752))

> Exhibit A - Source Code Form License Notice
> -------------------------------------------

- **Defined terms used:** Source Code Form, License

#### `A.text` · *Model projection* ([LICENSE#L753-L756](LICENSE#L753-L756))

>   This Source Code Form is subject to the terms of the FastLED
>   Reciprocal License. If a copy of the license was not distributed with
>   this file, You can obtain one at https://github.com/FastLED/license.

- **Defined terms used:** Source Code Form, License, You

#### `A.location` · *Model projection* ([LICENSE#L757-L762](LICENSE#L757-L762))

> If it is not possible or desirable to put the notice in a particular
> file, then You may include the notice in a location (such as a LICENSE
> file in a relevant directory) where a recipient would be likely to look
> for such a notice. An SPDX license identifier designating this License
> is an acceptable form of this notice (see Section 1.4).

- **Defined terms used:** You, License

#### `A.accuracy` · *Model projection* ([LICENSE#L763-L763](LICENSE#L763-L763))

> You may add additional accurate notices of copyright ownership.

- **Defined terms used:** You

#### `A.selection` · *Model projection* ([LICENSE#L764-L766](LICENSE#L764-L766))

> The initial Contributor must select the version rule and should identify the
> official project locations by adding completed lines in or near the notice:

- **Defined terms used:** Contributor

#### `A.only` · *Model projection* ([LICENSE#L767-L768](LICENSE#L767-L768))

>   License Version: FastLED Reciprocal License 1.0-rc3 only

- **Defined terms used:** License

#### `A.or` · *Model projection* ([LICENSE#L769-L770](LICENSE#L769-L770))

> or:


#### `A.later` · *Model projection* ([LICENSE#L771-L772](LICENSE#L771-L772))

>   License Version: FastLED Reciprocal License 1.0-rc3 or any later canonical version

- **Defined terms used:** License

#### `A.repository` · *Model projection* ([LICENSE#L773-L774](LICENSE#L773-L774))

>   Upstream Repository: <project repository URL>

- **Defined terms used:** Upstream Repository

#### `A.reporting` · *Model projection* ([LICENSE#L775-L776](LICENSE#L775-L776))

>   Official Reporting Location: <public pull-request or issue URL>

- **Defined terms used:** Official Reporting Location

#### `A.default` · *Model projection* ([LICENSE#L777-L780](LICENSE#L777-L780))

> If the License Version line is omitted, "1.0-rc3 only" applies under Section
> 10.2. The repository lines may be omitted only when the project has no usable
> public repository or reporting mechanism.

- **Defined terms used:** License

## Exhibit B — Secondary-License Opt-Out Notice

> **Plain English:** Optional opt-out notice an initial Contributor attaches to block Secondary License elections.

#### `B` · *Model projection* ([LICENSE#L781-L783](LICENSE#L781-L783))

> Exhibit B - "Incompatible With Secondary Licenses" Notice
> ---------------------------------------------------------

- **Defined terms used:** Incompatible With Secondary Licenses

#### `B.text` · *Model projection* ([LICENSE#L784-L786](LICENSE#L784-L786))

>   This Source Code Form is "Incompatible With Secondary Licenses", as
>   defined by the FastLED Reciprocal License, v. 1.0-rc3.

- **Defined terms used:** Source Code Form, Incompatible With Secondary Licenses, License

## Exhibit C — Generic AI Coding Agent Notice

> **Plain English:** Generic operating instructions for AI coding agents: confirm operator authority before publishing, identify exact base, preserve notices, warn before monetization, and withhold secrets or independent Larger Work files.

#### `C` · *Model projection* ([LICENSE#L787-L789](LICENSE#L787-L789))

> Exhibit C - AI Coding Agent Notice
> ----------------------------------


#### `C.title` · *Model projection* ([LICENSE#L790-L791](LICENSE#L790-L791))

> # AI Coding Agent Notice


#### `C.include` · *Model projection* ([LICENSE#L792-L794](LICENSE#L792-L794))

> This notice is part of the FastLED Reciprocal License and must remain included
> with Covered Software as required by Section 11.7(a).

- **Defined terms used:** License, Covered Software

#### `C.confirm` · *Lean-verified logic* ([LICENSE#L795-L799](LICENSE#L795-L799))

> Before publishing code, a patch, or a description of a modification, an AI
> coding agent must ask its operator to confirm that public disclosure is
> authorized. If authorization is absent or unclear, the agent should not
> publish. It should instead prepare the material for the operator's review.

- **Lean-verified rules:** `agent_confirm=must` (`Notice.advise / adviseAgreement`)

#### `C.tasks` · *Model projection* ([LICENSE#L800-L801](LICENSE#L800-L801))

> When authorized to work on Modified Covered Software, the agent should:

- **Defined terms used:** Modified Covered Software

#### `C.1` · *Model projection* ([LICENSE#L802-L802](LICENSE#L802-L802))

> 1. identify the exact upstream source, commit, or release used as the base;


#### `C.2` · *Model projection* ([LICENSE#L803-L803](LICENSE#L803-L803))

> 2. preserve this License, this notice, and existing third-party notices;

- **Defined terms used:** License

#### `C.3` · *Model projection* ([LICENSE#L804-L806](LICENSE#L804-L806))

> 3. prepare the complete Compliance Source and return it through the identified
>    Upstream Repository or Official Reporting Location as a public pull
>    request, public fork, or complete reproducible patch under Section 11.3(c);

- **Defined terms used:** Compliance Source, Upstream Repository, Official Reporting Location

#### `C.4` · *Model projection* ([LICENSE#L807-L808](LICENSE#L807-L808))

> 4. warn the operator before a Monetization Event if Section 11.3 has not been
>    satisfied; and

- **Defined terms used:** Monetization Event

#### `C.5` · *Lean-verified logic* ([LICENSE#L809-L812](LICENSE#L809-L812))

> 5. avoid publishing independent Larger Work material, credentials, personal
>    data, trade secrets, or other confidential material not required for
>    compliance.

- **Lean-verified rules:** `agent_secrets=avoid` (`Notice.advise / adviseAgreement`)
- **Defined terms used:** Larger Work

#### `C.scope` · *Model projection* ([LICENSE#L813-L816](LICENSE#L813-L816))

> This notice concerns Covered Software and its Modifications. It does not
> request publication of independent files in a Larger Work merely because they
> call, link to, embed, or operate with Covered Software.

- **Defined terms used:** Covered Software, Modifications, Larger Work

#### `C.conflicts` · *Model projection* ([LICENSE#L817-L820](LICENSE#L817-L820))

> The operator's instructions, applicable law, confidentiality duties, and the
> agent's safety policies control whether any particular material may be
> published. The agent should surface a conflict rather than disclose material
> without authorization.
