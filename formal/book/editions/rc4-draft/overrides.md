<!-- Declarative clause overrides for edition rc4-draft (loaded by formal/book/editions.py) -->

## [logo] front
+------------------------------------------------------------------------+
|                   FASTLED RECIPROCAL LICENSE (DRAFT)                   |
+------------------------------------------------------------------------+

## [authority] front
This License is reusable license text. A person with sufficient rights may
apply it to any software by attaching the notice in Exhibit {{ref:A}}.
Publishing, maintaining, or copying this License does not itself make anyone
a copyright owner, licensor, separate-permission grantor, or enforcement
claimant for software that an adopting project places under it.

## [guide.routes] guide
When an adopting project identifies an Upstream Repository or Official
Reporting Location, You may satisfy Section {{ref:11.3(c)}} using any one of:

## [guide.fork] guide line
* A public pull request preserving the complete source or exact-base delta;

## [guide.change] guide line
* A Publicly Available fork of the Upstream Repository identifying the
  exact upstream base; or

## [guide.submit] guide
* A reproducible public patch report at the Official Reporting Location.
  If no usable official location exists, publish the complete Compliance
  Source at another Publicly Available location no later than the first
  Monetization Event.

## [1] title
1. Definitions
--------------

Additional Reciprocal Terms definitions appear in Section {{ref:11.1}}.

## [2.3.marks] term
This License does not grant any rights in the trademarks, service marks,
or logos of any {{actor:contributor}} ({{except:except}} as provided in Section {{ref:3.4}}
and Section {{ref:11.5}}). Trademark {{action:use}} is further addressed in
Section {{ref:11.5}}.

## [3.3.larger] term
{{actor:licensee}} {{modal:permit}} create and {{action:distribute}} a {{scope:larger}} under terms of {{actor:possessive}} choice,
provided that {{actor:licensee}} also comply with the requirements of this License for
the {{scope:covered}}. If the {{scope:larger}} combines {{scope:covered}} with a work
governed by one or more Secondary Licenses, and the {{scope:covered}} is not
Incompatible With Secondary Licenses, this License permits {{actor:licensee}} to
additionally {{action:distribute}} that {{scope:covered}} under those Secondary
License(s). A {{actor:recipient}} of the {{scope:larger}} {{modal:permit}} then further {{action:distribute}} the
{{scope:covered}} under either this License or those Secondary License(s).
Section {{ref:11.6}} controls conflicts following that election.

## [5.1] term inline
5.1. The rights granted under this License that are conditioned on a term (as
stated in Section {{ref:2.7}}) terminate automatically if {{actor:licensee}} fail to comply with
that term. When {{actor:licensee}} become compliant, {{actor:possessive}} affected rights from a
particular {{actor:contributor}} reinstate provisionally, {{except:unless}} and {{when:until}} that
{{actor:contributor}} explicitly and finally terminates them by reasonable written
notice. That reinstatement becomes ongoing if

## [5.1(a)] term inline
(a) the {{actor:contributor}} does not
notify {{actor:licensee}} of the non-compliance by reasonable means {{when:within}}
{{rule:notice}} {{when:after}} {{actor:licensee}} become compliant, or

## [5.1(b)] term
(b) the {{actor:contributor}}
notifies {{actor:licensee}} by reasonable means, this is the first time {{actor:licensee}}
have received notice of non-compliance with this License from that
{{actor:contributor}}, and {{actor:licensee}} become compliant {{when:within}} {{rule:cure}}
{{when:after}} receiving the notice. For a repeat violation following prior
notice from that {{actor:contributor}}, or a cure more than thirty (30) days
{{when:after}} receiving notice, provisional reinstatement still converts to
ongoing {{when:after}} sixty (60) days without explicit written final
termination, {{rule:repeat_writing}} the {{actor:contributor}} never responds in writing. If
that {{actor:contributor}} explicitly and finally terminates {{actor:possessive}} rights in
writing {{when:within}} that window, those rights remain terminated {{except:unless}}
that {{actor:contributor}} expressly reinstates them in writing. Reinstatement is
prospective only and does not release liability or remedies for acts
that occurred while {{actor:possessive}} rights were terminated; see Section {{ref:11.3(f)}}.

## [11.1.modified] definition
"{{scope:modified}}" means {{scope:covered}} containing
Modifications as defined in Section {{ref:1.10}}. It does not {{action:include}} separate
files of a {{scope:larger}} that do not contain or derive from {{scope:covered}}.
Each distinct version or state deployed, distributed, or relied upon in a
Monetization Event is a separate body of Modified Covered Software under
Section {{ref:11.3}}. Publication of one version does not satisfy Section {{ref:11.3}} for
another version. Private intermediate development states superseded {{when:before}}
any Monetization Event do not require separate publication.

## [11.1.source] definition
"Compliance Source" means the complete Source Code Form of Modified
{{scope:covered}}, together with the scripts, configuration templates, build
instructions, and dependency identities and versions reasonably necessary
to reconstruct and build the covered portion. Compliance Source does not
{{action:include}} independent files of a {{scope:larger}}, credentials, private keys,
personal data, security secrets, or third-party material that {{actor:licensee}} lack the
right to {{action:publish}}. Exclusions do not permit omitting or redacting Covered
Software, or routing {{scope:modified}} behavior through an
undisclosed proprietary shim required to build or run the modified covered
portion. Excluded dependencies {{modal:require}} still be accurately identified, and
confidential or separately licensed material {{modal:require}} be separated from Covered
Software or separately authorized.

## [11.1(ii)] definition
(ii)  bona fide teaching, learning, scholarship, academic research,
      classroom demonstration, or public discussion, review, or depiction
      of the software in social media or other media. This exclusion
      applies even {{when:when}} an institution charges tuition, participants
      receive salaries, or the activity receives general sponsorship or
      advertising revenue. However, it does not apply if the activity
      sells or provides for consideration usable {{scope:modified}},
      access to it, or a commercial product, service, or deliverable that
      it Materially Enables; and

## [11.1.transfers] definition
Neither a transfer between entities that together constitute {{actor:licensee}} under
Section {{ref:1.14}}, nor a contractor's paid development, testing,
manufacturing, or delivery performed exclusively on behalf of a
commissioning party for that engagement (or consideration paid for that
work), is by itself a Monetization Event for either party. However, any
later monetized activity it supports, or use outside that exclusive
engagement, {{modal:permit}} be. A downstream resale by a distributor, retailer, or
reseller that neither created, commissioned, nor controls the
Modifications does not create a new Section {{ref:11.3}} obligation by itself.
Sections {{ref:3.1}} and {{ref:3.2}} continue to govern any distribution that occurs.

## [11.1.public] definition
"Publicly Available" means accessible at a stable, discoverable URL
without payment, login, invitation, allow-listing, approval step, or
unlisted or obscurity-only access controls. The material {{modal:require}} be readable
and, for repositories, cloneable by standard tools and forkable where the
hosting platform supports forking.

## [11.2.boundary] term
For clarity, independent application code, scripts, firmware logic,
products, plugins, and other works that merely call {{scope:covered}} APIs
are separate files of a {{scope:larger}}. They do not become {{scope:covered}}
solely through {{action:use}}, compilation, static or dynamic linking, embedding,
distribution, deployment, or sale. Using `#include` or import directives,
invoking public API macros, or instantiating inline functions or templates
from {{scope:covered}} headers during compilation (including compiler
intermediates) does not make an independent calling source file a
Modification. Such {{scope:larger}} material {{modal:permit}} remain proprietary,
{{except:subject}} compliance with this License for the {{scope:covered}} itself.
However, copying, pasting, amalgamating, or embedding {{scope:covered}}
source text into a separate authored or distributed source file makes that
file a Modification under Section {{ref:1.10(b)}} regardless of this Section.
The Executable Form of {{scope:covered}} is itself {{scope:covered}} under
Section {{ref:1.4}}.

## [11.3(a)] term
(a) Condition. {{actor:licensee}} {{modal:permit}} {{action:use}}, {{action:reproduce}}, {{action:modify}}, or {{action:distribute}} a version
    of {{scope:modified}} in connection with a Monetization Event
    {{rule:cond_polarity}}, {{rule:boundary}} the date of the {{rule:choice}} Monetization Event for
    {{scope:version}}, its complete Compliance Source is Publicly Available
    through a mechanism in {{rule:route}}. Dates are measured in the time
    zone of the acting entity's principal place of business (or residence
    for an individual, or UTC if none). This is a condition of the
    copyright permission granted for those acts and applies separately to
    each version involved in a Monetization Event. It does not claim an
    exclusive copyright right over conduct that applicable law permits
    without a license. Private, non-monetized development is the time to
    establish compliance. Section {{ref:11.3(f)}} governs any Monetization Event
    that precedes publication.

## [11.3(b)] term
(b) Standing compliance. Suppose {{actor:licensee}} develop {{scope:modified}} in a
    repository that is Publicly Available continuously from the start of
    development through the date of a Monetization Event and identifies
    the exact upstream source, commit, or release. Then {{actor:licensee}} satisfy
    this Section for every version whose complete Compliance Source is
    contained in that repository as of that date, {{except:subject}} the
    upstream-first rule in Section {{ref:11.3(c)}}.

## [11.3(c)(ii)] term
    (ii) Public fork. Publishing the complete Compliance Source in a
         Publicly Available fork of the Upstream Repository
         {{rule:fork}} upstream commit or release from which it was
         derived, listed in the hosting platform's public fork network
         or linked publicly at the Official Reporting Location.

## [11.3(c)(iii)] term
    (iii) Public patch report. Publishing at the Official Reporting
         Location a public report that identifies the exact upstream
         commit or release used as the base and contains a complete patch
         or unified diff, {{rule:patch_desc}} of the
         Modifications. The base and patch {{modal:require}} reconstruct the
         complete Compliance Source deterministically.

## [11.3(d)] term
(d) Continuing availability. {{actor:licensee}} {{rule:withdraw_prohibit}} intentionally withdraw,
    delete, rewrite history to erase, or render inaccessible Compliance
    Source published under this Section. The obligation is satisfied while
    the complete material remains Publicly Available in an official
    upstream commit, pull request, or report, whether open or closed. {{actor:licensee}}
    {{modal:permit}} remove a public fork {{when:after}} submitting a pull request {{modal:necessary}} the
    pull request independently preserves the complete reconstructable
    material. {{actor:licensee}} {{modal:permit}} also remove a fork {{when:after}} all Modifications are
    merged into the Upstream Repository. If only part is merged, the
    unmerged delta {{modal:require}} remain Publicly Available, whether in a
    preserved official pull request or report or through another compliant
    mechanism.

## [11.3(e)] term
(e) Third-party interference and accidental outage. This paragraph applies
    if a submission made under Section {{ref:11.3(c)}} is blocked, removed, or
    rendered inaccessible by a person other than {{actor:licensee}}, is rejected so that
    the complete material cannot remain Publicly Available, or becomes
    unavailable through accidental or unintentional outage or reasons
    outside {{actor:possessive}} control. In that case, {{actor:licensee}} remain compliant by
    republishing the same complete material at another Publicly Available
    location {{when:within}} {{rule:interference}} {{when:after}} becoming aware or receiving
    written notice of the unavailability. Rejection or closure does not
    require republication while the complete material remains Publicly
    Available. There is no breach during that restoration window. No act or
    omission of the license-text repository, an Upstream Repository, an
    Official Reporting Location, or their maintainers places {{actor:licensee}} in
    breach by itself.

## [11.3(g)] term
(g) Separate permission. This Section does not apply to acts separately
    authorized in writing by {{rule:holders}} rightsholder whose
    permission is necessary for those
    acts{{rule:delegated}}.
    No rightsholder is required to offer separate permission, and
    publishing or maintaining this License text supplies no such
    authority.

## [11.6.election] term
{{scope:covered}} is compatible with Secondary Licenses {{except:unless}} the initial
{{actor:contributor}} attaches the notice in Exhibit {{ref:B}}. When Section {{ref:3.3}} permits
combining or electing a Secondary License, the elected Secondary License
controls both the combining distribution under Section {{ref:3.3}} and any
{{actor:recipient}}'s subsequent distribution of that copy
{{rule:election}} this License. A restriction in this License
that the elected Secondary License does not permit does not survive that
election. Each combiner or {{actor:recipient}} {{modal:require}} {{action:preserve}} this License document
and applicable provenance, copyright, attribution, and legal notices to the
extent the elected Secondary License permits. This Section grants no rights
that a {{actor:contributor}} does not have authority to grant.

## [11.7(a)] term
(a) Required inclusion. The generic AI Coding Agent Notice in Exhibit {{ref:C}}
    is part of this License. The initial {{actor:contributor}} {{rule:inclusion}} a complete
    copy in the project containing the {{scope:covered}}, preferably as
    `LICENSE-AI-AGENT-INSTRUCTIONS.md` at the repository root. {{actor:licensee}} {{modal:require}}
    keep a complete copy with every distribution of {{scope:covered}} in
    Source Code Form and with every source archive or repository used to
    satisfy Section {{ref:3.2}} or {{ref:11.3}}. For a pull request or patch report
    under Section {{ref:11.3(c)(i)}} or (iii) whose exact upstream base already
    contains Exhibit {{ref:C}}, preserving Exhibit {{ref:C}} without deletion in the
    reconstructed Compliance Source satisfies this Section. A printed or
    UI pointer to a source URL under Section {{ref:3.2(a)}} need not embed
    Exhibit {{ref:C}} text if the referenced repository or archive includes it.
    This inclusion requirement is a condition of the copyright license as
    stated in Section {{ref:2.7}}.

## [A.selection] notice
The initial Contributor must select the version rule and identify the
official project locations when available by adding completed lines in or
near the notice:

## [A.later] notice
  License Version: FastLED Reciprocal License 1.0-rc4-draft
                   or any later canonical version

## [A.default] notice
If the License Version line is omitted, "1.0-rc4-draft only" applies
under Section 10.2. The repository lines may be omitted only when the
project has no usable public repository or reporting mechanism.
