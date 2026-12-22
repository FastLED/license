<!-- FastLED Reciprocal License — Reciprocal Definitions, Boundaries, and Public Availability (§§11.1–11.3) -->

## [11] title
11. Reciprocal Terms
--------------------

## [11.1] title
11.1. Additional Definitions

## [11.1.terms] term
Capitalized terms used in this Section {{ref:11}} and not defined here have the
meanings given in Section {{ref:1}}.

## [11.1.upstream] definition
"Upstream Repository" means a public version-control repository, if any,
that the initial {{actor:contributor}} identifies in or with the Exhibit {{ref:A}} notice as
the upstream repository for the {{scope:covered}}. An adopting project {{modal:permit}}
identify a successor location in that repository. This definition does not
give the repository maintainers any ownership, licensing, or enforcement
authority they do not {{except:otherwise}} possess.

## [11.1.official] definition
"Official Reporting Location" means the public pull-request or issue-reporting
location, if any, that the initial {{actor:contributor}} identifies in or with the
Exhibit {{ref:A}} notice for submission of Modifications. An adopting project {{modal:permit}}
identify a successor location through the Upstream Repository. This definition
does not give the location or its maintainers any ownership, licensing, or
enforcement authority they do not {{except:otherwise}} possess.

## [11.1.modified] definition
"{{scope:modified}}" means {{scope:covered}} containing
Modifications as defined in Section {{ref:1.10}}. It does not {{action:include}} separate
files of a {{scope:larger}} that do not contain or derive from {{scope:covered}}.
Each distinct version or state is a separate body of Modified Covered
Software for the purposes of Section {{ref:11.3}}; publication of one version does
not satisfy Section {{ref:11.3}} for another version.

## [11.1.source] definition
"Compliance Source" means the complete Source Code Form of Modified Covered
Software, together with the scripts, configuration templates, build
instructions, and identities and versions of dependencies reasonably necessary
to reconstruct and build the covered portion. Compliance Source does not
{{action:include}} independent files of a {{scope:larger}}, credentials, private keys,
personal data, security secrets, or third-party material that {{actor:licensee}} do not have
the right to {{action:publish}}. An exclusion does not permit omission or redaction of
{{scope:covered}}. Excluded dependencies {{modal:require}} still be accurately identified,
and confidential or separately licensed material {{modal:require}} be separated from
{{scope:covered}} or separately authorized.

## [11.1.material] definition
"Materially Enables" means that {{scope:modified}} performs a
substantial and non-incidental role in developing, producing, operating, or
delivering a product, device, software offering, service, access arrangement,
or contracted deliverable. It includes a modified tool used to develop or
produce a later monetized offering even if {{action:use}} of the tool stops {{when:before}} the
offering is sold. It excludes trivial administrative, background, or merely
incidental {{action:use}}.

## [11.1.event] definition
"Monetization Event" means an event in which {{actor:licensee}}, or a person acting under
{{actor:possessive}} authority, receive or become entitled to monetary or other valuable
consideration from any of the following involving a version of Modified
{{scope:covered}} that {{actor:licensee}} created, commissioned, or control:

## [11.1(a)] definition
(a) selling, licensing, leasing, renting, or {{except:otherwise}} transferring that
    version or a product, device, software offering, or other deliverable
    embodying {{scope:version}};

## [11.1(b)] definition
(b) providing a paid, sponsored, advertising-supported, customer-facing,
    hosted, or network service that the version {{rule:service_material}}, whether or
    not a copy is transferred to a customer;

## [11.1(c)] definition
(c) using the version privately or internally where it {{rule:internal_material}} the
    development, production, operation, or delivery of a monetized product,
    device, service, or deliverable; or

## [11.1(d)] definition
(d) receiving funding tied to a specific product, service, deliverable, or
    access arrangement that the version {{rule:funding_material}}.

## [11.1.exclusions] definition
The amount of consideration does not matter. The following {{rule:exclusions_polarity}}
Monetization Events:

## [11.1(i)] definition
(i)   private, non-monetized development, experimentation, or internal
      evaluation;

## [11.1(ii)] definition
(ii)  bona fide teaching, learning, scholarship, academic research,
      classroom demonstration, or public discussion, review, or depiction of
      the software in social media or other media, even {{when:when}} an institution
      charges tuition, participants receive salaries, or the activity receives
      general sponsorship or advertising revenue, provided the activity does
      not sell or provide for consideration usable {{scope:modified}},
      access to it, or a non-educational commercial product, service, or
      deliverable that it Materially Enables; and

## [11.1(iii)] definition
(iii) unrestricted donations, scholarships, or general grants that are not
      tied to a specific product, service, deliverable, or access arrangement.

## [11.1.transfers] definition
A transfer between entities that together constitute {{actor:licensee}} under Section {{ref:1.14}},
or to a contractor acting exclusively on {{actor:possessive}} behalf, is not by itself a
Monetization Event, but the later monetized activity it supports {{modal:permit}} be. A
downstream resale by a distributor, retailer, or reseller that neither
created, commissioned, nor controls the Modifications does not create a new
Section {{ref:11.3}} obligation by itself; Sections {{ref:3.1}} and {{ref:3.2}} continue to govern any
distribution that occurs.

## [11.1.public] definition
"Publicly Available" means accessible at a stable URL, without payment,
login, invitation, allow-listing, approval step, or any other special
access requirement, in a form that is readable and, for repositories,
cloneable by standard tools, and forkable where the hosting platform
supports forking.

## [11.2] title
11.2. Proprietary Larger Works

## [11.2.boundary] term
For clarity, independent application code, scripts, firmware logic,
products, plugins, and other works that merely call {{scope:covered}} APIs are
separate files of a {{scope:larger}}. They do not become {{scope:covered}}
solely through {{action:use}}, compilation, static or dynamic linking, embedding,
distribution, deployment, or sale. Such {{scope:larger}} material {{modal:permit}} remain
proprietary, {{except:subject}} compliance with this License for the Covered
Software itself. However, a file that contains {{scope:covered}} —
including by textual inclusion, amalgamation, macro expansion, or
copying — is a Modification under Section {{ref:1.10(b)}} regardless of this
Section, and the Executable Form of {{scope:covered}} is itself Covered
Software under Section {{ref:1.4}}.

## [11.3] title
11.3. Public Availability Condition

## [11.3(a)] term
(a) Condition. {{actor:licensee}} {{modal:permit}} {{action:use}}, {{action:reproduce}}, {{action:modify}}, or {{action:distribute}} a version of
    {{scope:modified}} in connection with a Monetization Event {{rule:cond_polarity}},
    {{rule:boundary}} the date of the {{rule:choice}} Monetization Event for {{scope:version}}
    (measured in the time zone of {{actor:possessive}} principal place of business), its
    complete Compliance Source is Publicly Available through a mechanism in
    {{rule:route}}. This is a condition of the copyright permission granted
    for those acts, applies separately to each version involved in a
    Monetization Event, and does not claim an exclusive copyright right over
    conduct that applicable law permits without a license. The private,
    non-monetized development period is the time in which to establish
    compliance. Section {{ref:11.3(f)}} governs a Monetization Event that precedes
    publication.

## [11.3(b)] term
(b) Standing compliance. If {{actor:licensee}} develop {{scope:modified}} in a
    repository that is Publicly Available at all times from the start of
    development through the date of a Monetization Event, and that
    repository identifies the exact upstream source, commit, or release from
    which the work is derived, {{actor:licensee}} satisfy this Section for every
    version whose complete Compliance Source is contained in that repository
    as of that date, {{except:subject}} the upstream-first rule in Section {{ref:11.3(c)}}.

## [11.3(c)] term
(c) Upstream-first mechanisms. If a usable Upstream Repository or Official
    Reporting Location has been identified, {{actor:licensee}} {{modal:require}} {{action:use}} at least one of the
    following official-project mechanisms:

## [11.3(c)(i)] term
    (i)  Public pull request. Submitting a public pull request to the Upstream
         Repository that independently preserves the complete Compliance
         Source or a complete reconstructable delta against an exact upstream
         commit.

## [11.3(c)(ii)] term
    (ii) Public fork. Publishing the complete Compliance Source in a Publicly
         Available fork of the Upstream Repository {{rule:fork}}
         upstream commit or release from which it was derived.

## [11.3(c)(iii)] term
    (iii) Public patch report. Publishing at the Official Reporting Location a
         public report that identifies the exact upstream commit or release
         used as the base and contains a complete patch or unified diff,
         {{rule:patch_desc}} of the Modifications. The base and
         patch {{modal:require}} reconstruct the complete Compliance Source deterministically.

## [11.3(c).fallback] term
    If no usable Upstream Repository or Official Reporting Location is
    available, {{actor:licensee}} {{modal:permit}} instead {{action:publish}} the same material at another Publicly
    Available location. Convenience alone {{rule:fallback_guard}} bypassing an
    available official-project mechanism.

## [11.3(d)] term
(d) Continuing availability. {{actor:licensee}} {{rule:withdraw_prohibit}} intentionally withdraw, delete, or
    render inaccessible Compliance Source published under this Section. The
    obligation is satisfied while the complete material remains Publicly
    Available in an official upstream commit, pull request, or report, whether
    the pull request or report is open or closed. {{actor:licensee}} {{modal:permit}} remove a public fork
    {{when:after}} submitting a pull request {{modal:necessary}} the pull request independently
    preserves the complete reconstructable material. {{actor:licensee}} {{modal:permit}} also remove a
    fork {{when:after}} all Modifications are merged into the Upstream Repository. If
    only part of the Modifications is merged, the unmerged delta {{modal:require}} remain
    Publicly Available through another compliant mechanism.

## [11.3(e)] term
(e) Third-party interference. If a submission made under Section {{ref:11.3(c)}} is
    blocked, removed, or rendered inaccessible by a person other than {{actor:licensee}}, is
    rejected in a manner that prevents the complete material from remaining
    Publicly Available, or if the official location or its hosting platform
    becomes unavailable for reasons outside {{actor:possessive}} control, {{actor:licensee}} remain compliant
    if {{actor:licensee}} republish the same complete material at another Publicly Available
    location {{when:within}} {{rule:interference}} {{when:after}} becoming aware of the interference
    or unavailability. Rejection or closure does not require republication
    while the complete material remains Publicly Available. There is no breach
    during that outside-control window. No act or omission of the license-text
    repository, an Upstream Repository, an Official Reporting Location, or
    their maintainers places {{actor:licensee}} in breach by itself.

## [11.3(f)] term
(f) Timing and consequences. Section {{ref:5.1}} applies to any failure to
    satisfy this Section. Publication {{when:after}} the date of a Monetization Event
    does not retroactively authorize any licensed act that occurred in
    connection with that event while this Section was unsatisfied. Later
    publication restores rights only prospectively, {{except:subject}} Section {{ref:5.1}};
    it does not release claims or remedies for earlier unlicensed acts.

## [11.3(g)] term
(g) Separate permission. This Section does not apply to acts separately
    authorized in writing by {{rule:holders}} rightsholder whose permission is necessary
    for those acts{{rule:delegated}}. No rightsholder is required to offer separate permission, and
    publishing or maintaining this License text supplies no such authority.

## [11.3(h)] term
(h) Relationship to Sections {{ref:3.1}} and {{ref:3.2}}. This Section is in addition
    to, and does not replace, {{actor:possessive}} obligations under Sections {{ref:3.1}} and
    {{ref:3.2}}. Publication under Section {{ref:11.3(c)(i)}} satisfies Section {{ref:3.2(a)}}
    with respect to {{scope:modified}} {{modal:necessary}} the pull request
    provides the Source Code Form required by Section {{ref:3.2(a)}} and {{actor:licensee}} inform
    recipients of its location. A public fork or patch satisfies Section
    {{ref:3.2(a)}} only {{when:when}} the disclosed material and {{actor:recipient}} notice independently
    meet that Section.
