# Edition diff: `rc3` → `rc4-draft`

## Backwards compatibility

- Status: **PASS**
- Notice: 2 Lean normative rule(s) changed: control, repeat_writing

## Lean rule changes

| Slot | Old (`rc3`) | New (`rc4-draft`) | English change |
| --- | --- | --- | --- |
| `control` | `greater` | `inclusive` | `more than` → `at least` |
| `repeat_writing` | `unless` | `even_if` | `unless` → `even if` |

## Affected clauses

### `logo`

```diff
--- rc3/logo
+++ rc4-draft/logo
@@ -1,30 +1,4 @@
-```
-__/\\\\\\\\\\\\\\\____________________________________________/\\\______________/\\\\\\\\\\\\\\\__/\\\\\\\\\\\\____                               
- _\/\\\///////////____________________________________________\/\\\_____________\/\\\///////////__\/\\\////////\\\__                              
-  _\/\\\_____________________________________________/\\\______\/\\\_____________\/\\\_____________\/\\\______\//\\\_                             
-   _\/\\\\\\\\\\\______/\\\\\\\\\_____/\\\\\\\\\\__/\\\\\\\\\\\_\/\\\_____________\/\\\\\\\\\\\_____\/\\\_______\/\\\_                            
-    _\/\\\///////______\////////\\\___\/\\\//////__\////\\\////__\/\\\_____________\/\\\///////______\/\\\_______\/\\\_                           
-     _\/\\\_______________/\\\\\\\\\\__\/\\\\\\\\\\____\/\\\______\/\\\_____________\/\\\_____________\/\\\_______\/\\\_                          
-      _\/\\\______________/\\\/////\\\__\////////\\\____\/\\\_/\\__\/\\\_____________\/\\\_____________\/\\\_______/\\\__                         
-       _\/\\\_____________\//\\\\\\\\/\\__/\\\\\\\\\\____\//\\\\\___\/\\\\\\\\\\\\\\\_\/\\\\\\\\\\\\\\\_\/\\\\\\\\\\\\/___                        
-        _\///_______________\////////\//__\//////////______\/////____\///////////////__\///////////////__\////////////_____                       
-__/\\\\\\\\\\\\\__________________/\\\_________/\\\\\\________________________                                                                    
- _\/\\\/////////\\\_______________\/\\\________\////\\\________________________                                                                   
-  _\/\\\_______\/\\\_______________\/\\\___________\/\\\_____/\\\_______________                                                                  
-   _\/\\\\\\\\\\\\\/___/\\\____/\\\_\/\\\___________\/\\\____\///______/\\\\\\\\_                                                                 
-    _\/\\\/////////____\/\\\___\/\\\_\/\\\\\\\\\_____\/\\\_____/\\\___/\\\//////__                                                                
-     _\/\\\_____________\/\\\___\/\\\_\/\\\////\\\____\/\\\____\/\\\__/\\\_________                                                               
-      _\/\\\_____________\/\\\___\/\\\_\/\\\__\/\\\____\/\\\____\/\\\_\//\\\________                                                              
-       _\/\\\_____________\//\\\\\\\\\__\/\\\\\\\\\___/\\\\\\\\\_\/\\\__\///\\\\\\\\_                                                             
-        _\///_______________\/////////___\/////////___\/////////__\///_____\////////__                                                            
-__/\\\_________________________________________________________________________________________________________/\\\___________/\\\\\\\____        
- _\/\\\_____________________________________________________________________________________________________/\\\\\\\_________/\\\/////\\\__       
-  _\/\\\______________/\\\__________________________________________________________________________________\/////\\\________/\\\____\//\\\_      
-   _\/\\\_____________\///______/\\\\\\\\_____/\\\\\\\\___/\\/\\\\\\____/\\\\\\\\\\_____/\\\\\\\\________________\/\\\_______\/\\\_____\/\\\_     
-    _\/\\\______________/\\\___/\\\//////____/\\\/////\\\_\/\\\////\\\__\/\\\//////____/\\\/////\\\_______________\/\\\_______\/\\\_____\/\\\_    
-     _\/\\\_____________\/\\\__/\\\__________/\\\\\\\\\\\__\/\\\__\//\\\_\/\\\\\\\\\\__/\\\\\\\\\\\________________\/\\\_______\/\\\_____\/\\\_   
-      _\/\\\_____________\/\\\_\//\\\________\//\\///////___\/\\\___\/\\\_\////////\\\_\//\\///////_________________\/\\\_______\//\\\____/\\\__  
-       _\/\\\\\\\\\\\\\\\_\/\\\__\///\\\\\\\\__\//\\\\\\\\\\_\/\\\___\/\\\__/\\\\\\\\\\__\//\\\\\\\\\\_______________\/\\\__/\\\__\///\\\\\\\/___ 
-        _\///////////////__\///_____\////////____\//////////__\///____\///__\//////////____\//////////________________\///__\///_____\///////_____                                                                                                                 
-```
++------------------------------------------------------------------------+
+|                   FASTLED RECIPROCAL LICENSE (DRAFT)                   |
++------------------------------------------------------------------------+
```

### `title`

```diff
--- rc3/title
+++ rc4-draft/title
@@ -1,3 +1,3 @@
-FastLED Reciprocal License, Version 1.0-rc3
-===========================================
+FastLED Reciprocal License, Version 1.0-rc4-draft
+=================================================
```

### `authority`

```diff
--- rc3/authority
+++ rc4-draft/authority
@@ -1,6 +1,6 @@
 This License is reusable license text. A person with sufficient rights may
-apply it to any software by attaching the notice in Exhibit A. Publishing,
-maintaining, or copying this License does not itself make anyone a copyright
-owner, licensor, separate-permission grantor, or enforcement claimant for software
-that an adopting project places under it.
+apply it to any software by attaching the notice in Exhibit A.
+Publishing, maintaining, or copying this License does not itself make anyone
+a copyright owner, licensor, separate-permission grantor, or enforcement
+claimant for software that an adopting project places under it.
```

### `identifier`

```diff
--- rc3/identifier
+++ rc4-draft/identifier
@@ -1,2 +1,2 @@
-  LicenseRef-FastLED-Reciprocal-1.0-rc3
+  LicenseRef-FastLED-Reciprocal-1.0-rc4-draft
```

### `status`

```diff
--- rc3/status
+++ rc4-draft/status
@@ -1,2 +1,2 @@
-The "-rc3" suffix marks this text as a release candidate. The identifier
+The "-rc4-draft" suffix marks this text as a release candidate. The identifier
 without an "-rc" suffix is reserved for the reviewed and adopted text; see
```

### `guide.secondary`

```diff
--- rc3/guide.secondary
+++ rc4-draft/guide.secondary
@@ -1,6 +1,6 @@
 * Unless an adopter attaches Exhibit B, Covered Software may be combined with
-  the named GPL-family Secondary Licenses under Section 3.3. A recipient who
-  elects a Secondary License follows that license where its terms conflict
-  with this License, while preserving applicable license and provenance
-  notices.
+  the named GPL-family Secondary Licenses under Section 3.3. The elected
+  Secondary License controls conflicts on the combining distribution and
+  recipient elections while preserving notices, but does not excuse Section
+  11.3 for Modifications You created, commissioned, or control.
```

### `guide.routes`

```diff
--- rc3/guide.routes
+++ rc4-draft/guide.routes
@@ -1,3 +1,3 @@
-When an adopting project identifies an Upstream Repository and Official
-Reporting Location:
+When an adopting project identifies an Upstream Repository or Official
+Reporting Location, You may satisfy Section 11.3(c) using any one of:
```

### `guide.fork`

```diff
--- rc3/guide.fork
+++ rc4-draft/guide.fork
@@ -1 +1 @@
-* Fork that Upstream Repository.
+* A public pull request preserving the complete source or exact-base delta;
```

### `guide.change`

```diff
--- rc3/guide.change
+++ rc4-draft/guide.change
@@ -1 +1,2 @@
-* Make Your Covered Software changes in that public fork.
+* A Publicly Available fork of the Upstream Repository identifying the
+  exact upstream base; or
```

### `guide.submit`

```diff
--- rc3/guide.submit
+++ rc4-draft/guide.submit
@@ -1,3 +1,5 @@
-* Submit the complete covered delta through the designated public project
-  mechanism no later than the first Monetization Event.
+* A reproducible public patch report at the Official Reporting Location.
+  If no usable official location exists, publish the complete Compliance
+  Source at another Publicly Available location no later than the first
+  Monetization Event.
```

### `1`

```diff
--- rc3/1
+++ rc4-draft/1
@@ -3 +3,3 @@
 
+Additional Reciprocal Terms definitions appear in Section 11.1.
+
```

### `1.14(b)`

```diff
--- rc3/1.14(b)
+++ rc4-draft/1.14(b)
@@ -1,2 +1,2 @@
-(b) ownership of more than
+(b) ownership of at least
     fifty percent (50%) of the outstanding shares or beneficial
```

### `2.3.marks`

```diff
--- rc3/2.3.marks
+++ rc4-draft/2.3.marks
@@ -1,5 +1,5 @@
 This License does not grant any rights in the trademarks, service marks,
-or logos of any Contributor (except as may be necessary to comply with
-the notice requirements in Section 3.4). Trademark use is further
-addressed in Section 11.5.
+or logos of any Contributor (except as provided in Section 3.4
+and Section 11.5). Trademark use is further addressed in
+Section 11.5.
```

### `2.7.conditions`

```diff
--- rc3/2.7.conditions
+++ rc4-draft/2.7.conditions
@@ -1,5 +1,9 @@
 Sections 3.1, 3.2, 3.3, and 3.4 are conditions of the licenses granted
-in Section 2.1. Sections 11.3 and 11.7(a) are conditions of, and limitations
-on the scope of, the license granted in Section 2.1(a) only; neither is a
-condition of the patent license granted in Section 2.1(b).
+in Section 2.1. Sections 11.3 and 11.7(a) are conditions of, and
+limitations on the scope of, the license granted in Section 2.1(a)
+only; neither is a condition of the patent license granted in Section 2.1(b).
+For clarity, a failure to comply solely with Section 11.3, Section
+11.7(a), or both does not condition or terminate the patent license in
+Section 2.1(b), even if that failure also implicates Sections 3.1,
+3.2, 3.3, or 3.4.
```

### `3.3.larger`

```diff
--- rc3/3.3.larger
+++ rc4-draft/3.3.larger
@@ -2,10 +2,10 @@
 provided that You also comply with the requirements of this License for
-the Covered Software. If the Larger Work is a combination of Covered
-Software with a work governed by one or more Secondary Licenses, and the
-Covered Software is not Incompatible With Secondary Licenses, this License
-permits You to additionally distribute such Covered Software under the terms
-of such Secondary License or Licenses, so that a recipient of the Larger Work
-may, at its option, further distribute the Covered Software under the terms of
-either this License or such Secondary License or Licenses. Section 11.6
-controls conflicts following that election.
+the Covered Software. If the Larger Work combines Covered Software with a work
+governed by one or more Secondary Licenses, and the Covered Software is not
+Incompatible With Secondary Licenses, this License permits You to
+additionally distribute that Covered Software under those Secondary
+License(s). A recipient of the Larger Work may then further distribute the
+Covered Software under either this License or those Secondary License(s).
+Section 11.6 controls conflicts for both that combining distribution and
+any recipient's election.
```

### `5.1`

```diff
--- rc3/5.1
+++ rc4-draft/5.1
@@ -1,5 +1,7 @@
-5.1. The rights granted under this License will terminate automatically if You
-fail to comply with any of its terms. For a first, non-willful non-compliance
-with respect to a particular Contributor, Your rights from that Contributor
-are reinstated provisionally when You become compliant. That reinstatement
-becomes ongoing if +5.1. The rights granted under this License that are conditioned on a term (as
+stated in Section 2.7) terminate automatically if You fail to comply with
+that term. When You become compliant with that term, Your affected rights
+from a particular Contributor reinstate provisionally. If You have not
+previously received notice of non-compliance from that Contributor, that
+reinstatement becomes ongoing (and cannot be defeated by written final
+termination) if
```

### `5.1(a)`

```diff
--- rc3/5.1(a)
+++ rc4-draft/5.1(a)
@@ -1,3 +1,3 @@
-(a) the Contributor does not notify You of the non-
-compliance by reasonable means within sixty (60) days after You become
-compliant, or +(a) that Contributor does not notify You of the
+non-compliance by reasonable means prior to sixty (60) days after
+compliance, or
```

### `5.1(b)`

```diff
--- rc3/5.1(b)
+++ rc4-draft/5.1(b)
@@ -1,9 +1,14 @@
-(b) the Contributor notifies You and You become compliant within
-thirty (30) days after receiving the notice. If You were already compliant
-when notice arrived, the thirty-day requirement is satisfied. After a repeat
-violation following such notice, or after a willful violation, Your rights
-remain terminated unless the affected Contributor expressly reinstates them
-in writing. Reinstatement is prospective only and does not release liability
-or remedies for acts that occurred while Your rights were terminated; see
-Section 11.3(f).
+(b) You are already compliant when that first notice arrives
+or become compliant within thirty (30) days after receiving it. For a repeat
+violation following prior notice from that Contributor, or a cure more than
+thirty (30) days after notice, provisional reinstatement converts to ongoing
+sixty (60) days after You both become compliant and notify that
+Contributor in writing by reasonable means of compliance, without explicit
+written final termination, even if that Contributor never responds. For a
+repeat violation or uncured expiration of the thirty-day first-notice
+period, explicit written final termination by that Contributor at any time on
+or after that event (whether before or within that sixty-day period) keeps
+those rights terminated unless expressly reinstated in writing. Reinstatement
+is prospective only and does not release liability or remedies for acts that
+occurred while Your rights were terminated; see Section 11.3(f).
```

### `11.1.modified`

```diff
--- rc3/11.1.modified
+++ rc4-draft/11.1.modified
@@ -2,6 +2,9 @@
 Modifications as defined in Section 1.10. It does not include separate
-files of a Larger Work that do not contain or derive from Covered Software.
-Each distinct version or state is a separate body of Modified Covered
-Software for the purposes of Section 11.3; publication of one version does
-not satisfy Section 11.3 for another version.
+files of a Larger Work that are not Modifications under Section 1.10.
+Each distinct version or state deployed, distributed, or relied upon in a
+Monetization Event is a separate body of Modified Covered Software under
+Section 11.3. Publication of one version does not satisfy Section 11.3 for
+another version. Private intermediate development states superseded before
+deployment, distribution, or monetized reliance do not require separate
+publication.
```

### `11.1.source`

```diff
--- rc3/11.1.source
+++ rc4-draft/11.1.source
@@ -1,11 +1,17 @@
-"Compliance Source" means the complete Source Code Form of Modified Covered
-Software, together with the scripts, configuration templates, build
-instructions, and identities and versions of dependencies reasonably necessary
+"Compliance Source" means the complete Source Code Form of Modified
+Covered Software, together with the scripts, configuration templates, build
+instructions, and dependency identities and versions reasonably necessary
 to reconstruct and build the covered portion. Compliance Source does not
 include independent files of a Larger Work, credentials, private keys,
-personal data, security secrets, or third-party material that You do not have
-the right to publish. An exclusion does not permit omission or redaction of
-Covered Software. Excluded dependencies must still be accurately identified,
-and confidential or separately licensed material must be separated from
-Covered Software or separately authorized.
+personal data, security secrets, or third-party material that You lack the
+right to publish. Exclusions do not permit omitting or redacting Covered
+Software, or splitting Modifications out into an unpublished shim, wrapper,
+or binary component created, commissioned, or controlled by You (whether or
+not named) that is required to build or run the modified covered portion.
+Accurately identifying an external third-party, platform, RTOS, or
+silicon-SDK dependency You lack the right to publish, or exposing a
+documented abstract interface in Covered Software that builds independently,
+is permitted. Excluded dependencies must still be accurately identified, and
+confidential or separately licensed material must be separated from Covered
+Software or separately authorized.
```

### `11.1(ii)`

```diff
--- rc3/11.1(ii)
+++ rc4-draft/11.1(ii)
@@ -1,9 +1,10 @@
 (ii)  bona fide teaching, learning, scholarship, academic research,
-      classroom demonstration, or public discussion, review, or depiction of
-      the software in social media or other media, even when an institution
-      charges tuition, participants receive salaries, or the activity receives
-      general sponsorship or advertising revenue, provided the activity does
-      not sell or provide for consideration usable Modified Covered Software,
-      access to it, or a non-educational commercial product, service, or
-      deliverable that it Materially Enables; and
+      classroom demonstration, or public discussion, review, or depiction
+      of the software in social media or other media. This exclusion
+      applies even when an institution charges tuition, participants
+      receive salaries, or the activity receives general sponsorship or
+      advertising revenue. However, it does not apply if the activity
+      sells or provides for consideration usable Modified Covered Software,
+      access to it, or a commercial product, service, or deliverable that
+      it Materially Enables; and
```

### `11.1.transfers`

```diff
--- rc3/11.1.transfers
+++ rc4-draft/11.1.transfers
@@ -1,8 +1,15 @@
-A transfer between entities that together constitute You under Section 1.14,
-or to a contractor acting exclusively on Your behalf, is not by itself a
-Monetization Event, but the later monetized activity it supports may be. A
-downstream resale by a distributor, retailer, or reseller that neither
-created, commissioned, nor controls the Modifications does not create a new
-Section 11.3 obligation by itself; Sections 3.1 and 3.2 continue to govern any
-distribution that occurs.
+A transfer between entities that together constitute You under Section
+1.14 is not by itself a Monetization Event for either party. Nor is a
+contractor's paid development, testing, manufacturing, or internal delivery
+of Modifications created at the direction of, commissioned by, or
+controlled by a commissioning party exclusively for that party's internal
+development or supply chain (or consideration paid for that work). This
+contractor exclusion does not cover a finished product, service, or
+deliverable supplied to an end customer or exempt institution. However, any
+later monetized activity it supports, or use outside that exclusive
+engagement, may be a Monetization Event. A downstream resale by a
+distributor, retailer, or reseller that neither created, commissioned, nor
+controls the Modifications does not create a new Section 11.3 obligation
+by itself. Sections 3.1 and 3.2 continue to govern any distribution that
+occurs.
```

### `11.1.public`

```diff
--- rc3/11.1.public
+++ rc4-draft/11.1.public
@@ -1,6 +1,6 @@
-"Publicly Available" means accessible at a stable URL, without payment,
-login, invitation, allow-listing, approval step, or any other special
-access requirement, in a form that is readable and, for repositories,
-cloneable by standard tools, and forkable where the hosting platform
-supports forking.
+"Publicly Available" means accessible at a stable, discoverable URL
+without payment, login, invitation, allow-listing, approval step, or
+unlisted or obscurity-only access controls. The material must be readable
+and, for repositories, cloneable by standard tools and forkable where the
+hosting platform supports forking.
```

### `11.2.boundary`

```diff
--- rc3/11.2.boundary
+++ rc4-draft/11.2.boundary
@@ -1,12 +1,17 @@
 For clarity, independent application code, scripts, firmware logic,
-products, plugins, and other works that merely call Covered Software APIs are
-separate files of a Larger Work. They do not become Covered Software
+products, plugins, and other works that merely call or implement
+Covered Software APIs or documented abstract interfaces are separate files
+of a Larger Work. They do not become Covered Software
 solely through use, compilation, static or dynamic linking, embedding,
-distribution, deployment, or sale. Such Larger Work material may remain
-proprietary, subject to compliance with this License for the Covered
-Software itself. However, a file that contains Covered Software —
-including by textual inclusion, amalgamation, macro expansion, or
-copying — is a Modification under Section 1.10(b) regardless of this
-Section, and the Executable Form of Covered Software is itself Covered
-Software under Section 1.4.
+distribution, deployment, or sale. Using `#include` or import directives,
+invoking macros, or instantiating inline functions or templates from
+Covered Software headers during compilation (including compiler
+intermediates) does not make an independent calling source file a
+Modification. Such Larger Work material may remain proprietary,
+subject to compliance with this License for the Covered Software itself.
+However, copying, pasting, amalgamating, or embedding Covered Software
+source text into a separate authored or distributed source file makes that
+file a Modification under Section 1.10(b) regardless of this Section.
+The Executable Form of Covered Software is itself Covered Software under
+Section 1.4.
```

### `11.3(a)`

```diff
--- rc3/11.3(a)
+++ rc4-draft/11.3(a)
@@ -1,13 +1,18 @@
-(a) Condition. You may use, reproduce, modify, or distribute a version of
-    Modified Covered Software in connection with a Monetization Event only if,
-    on or before the date of the earliest Monetization Event for that version
-    (measured in the time zone of Your principal place of business), its
-    complete Compliance Source is Publicly Available through a mechanism in
-    Section 11.3(c). This is a condition of the copyright permission granted
-    for those acts, applies separately to each version involved in a
-    Monetization Event, and does not claim an exclusive copyright right over
-    conduct that applicable law permits without a license. The private,
-    non-monetized development period is the time in which to establish
-    compliance. Section 11.3(f) governs a Monetization Event that precedes
-    publication.
+(a) Condition. You may use, reproduce, modify, or distribute a version
+    of Modified Covered Software in connection with a Monetization Event
+    only if, on or before the date of the earliest Monetization Event for
+    that version, its complete Compliance Source is Publicly Available
+    through a mechanism in Section 11.3(c). Where consideration or tied
+    funding is received or becomes due before a version exists or is
+    placed into monetized use, its deadline is no later than the date
+    it is first deployed, distributed, or used to develop, fulfill, or
+    operate the monetized offering. Dates are measured in the time zone of
+    the acting entity's principal place of business (or residence for an
+    individual, or UTC if none). This is a condition of the copyright
+    permission granted for those acts and applies separately to each
+    version involved in a Monetization Event. It does not claim an
+    exclusive copyright right over conduct that applicable law permits
+    without a license. Private, non-monetized development is the time to
+    establish compliance. Section 11.3(f) governs any Monetization Event
+    whose date precedes publication.
```

### `11.3(b)`

```diff
--- rc3/11.3(b)
+++ rc4-draft/11.3(b)
@@ -1,8 +1,8 @@
-(b) Standing compliance. If You develop Modified Covered Software in a
-    repository that is Publicly Available at all times from the start of
-    development through the date of a Monetization Event, and that
-    repository identifies the exact upstream source, commit, or release from
-    which the work is derived, You satisfy this Section for every
-    version whose complete Compliance Source is contained in that repository
-    as of that date, subject to the upstream-first rule in Section 11.3(c).
+(b) Standing compliance. Suppose You develop Modified Covered Software in a
+    repository that is Publicly Available continuously from the start of
+    development through the date of a Monetization Event and identifies
+    the exact upstream source, commit, or release. Then You satisfy
+    this Section for every version whose complete Compliance Source is
+    contained in that repository as of that date, subject to the
+    upstream-first rule in Section 11.3(c).
```

### `11.3(c)(ii)`

```diff
--- rc3/11.3(c)(ii)
+++ rc4-draft/11.3(c)(ii)
@@ -1,4 +1,7 @@
-    (ii) Public fork. Publishing the complete Compliance Source in a Publicly
-         Available fork of the Upstream Repository that identifies the exact
-         upstream commit or release from which it was derived.
+    (ii) Public fork. Publishing the complete Compliance Source in a
+         Publicly Available fork of the Upstream Repository
+         that identifies the exact upstream commit or release from which it was
+         derived, on the fork's default branch or a clearly identified
+         branch, tag, or release, listed in the hosting platform's public
+         fork network or linked publicly at the Official Reporting Location.
```

### `11.3(c)(iii)`

```diff
--- rc3/11.3(c)(iii)
+++ rc4-draft/11.3(c)(iii)
@@ -1,6 +1,7 @@
-    (iii) Public patch report. Publishing at the Official Reporting Location a
-         public report that identifies the exact upstream commit or release
-         used as the base and contains a complete patch or unified diff,
-         together with a short description of the Modifications. The base and
-         patch must reconstruct the complete Compliance Source deterministically.
+    (iii) Public patch report. Publishing at the Official Reporting
+         Location a public report that identifies the exact upstream
+         commit or release used as the base and contains a complete patch
+         or unified diff, together with a short description of the
+         Modifications. The base and patch must reconstruct the
+         complete Compliance Source deterministically.
```

### `11.3(d)`

```diff
--- rc3/11.3(d)
+++ rc4-draft/11.3(d)
@@ -1,11 +1,13 @@
-(d) Continuing availability. You must not intentionally withdraw, delete, or
-    render inaccessible Compliance Source published under this Section. The
-    obligation is satisfied while the complete material remains Publicly
-    Available in an official upstream commit, pull request, or report, whether
-    the pull request or report is open or closed. You may remove a public fork
-    after submitting a pull request only if the pull request independently
-    preserves the complete reconstructable material. You may also remove a
-    fork after all Modifications are merged into the Upstream Repository. If
-    only part of the Modifications is merged, the unmerged delta must remain
-    Publicly Available through another compliant mechanism.
+(d) Continuing availability. You must not intentionally withdraw,
+    delete, rewrite history to erase, or render inaccessible Compliance
+    Source published under this Section. The obligation is satisfied while
+    the complete material remains Publicly Available in an official
+    upstream commit, pull request, or report, whether open or closed. You
+    may remove a public fork after submitting a pull request only if the
+    pull request independently preserves the complete reconstructable
+    material. You may also remove a fork after all Modifications are
+    merged into the Upstream Repository. If only part is merged, the
+    unmerged delta must remain Publicly Available, whether in a
+    preserved official pull request or report or through another compliant
+    mechanism.
```

### `11.3(e)`

```diff
--- rc3/11.3(e)
+++ rc4-draft/11.3(e)
@@ -1,13 +1,17 @@
-(e) Third-party interference. If a submission made under Section 11.3(c) is
-    blocked, removed, or rendered inaccessible by a person other than You, is
-    rejected in a manner that prevents the complete material from remaining
-    Publicly Available, or if the official location or its hosting platform
-    becomes unavailable for reasons outside Your control, You remain compliant
-    if You republish the same complete material at another Publicly Available
-    location within thirty (30) days after becoming aware of the interference
-    or unavailability. Rejection or closure does not require republication
-    while the complete material remains Publicly Available. There is no breach
-    during that outside-control window. No act or omission of the license-text
-    repository, an Upstream Repository, an Official Reporting Location, or
-    their maintainers places You in breach by itself.
+(e) Third-party interference and accidental outage. This paragraph applies
+    if a publication or submission under Section 11.3(c) is blocked,
+    removed, or rendered inaccessible by a person other than You, is
+    rejected so that the complete material cannot remain Publicly Available,
+    or becomes unavailable through accidental or unintentional deletion or
+    outage or reasons outside Your control. In that case, You remain
+    compliant by restoring public access or republishing the same complete
+    material through another usable Section 11.3(c) mechanism (or, if none
+    is usable, another Publicly Available location) within
+    thirty (30) days after becoming aware or receiving written notice
+    of the unavailability. Rejection or closure does not require
+    republication while the complete material remains Publicly Available.
+    There is no breach during that restoration window. No act or omission
+    of the license-text repository, an Upstream Repository, an Official
+    Reporting Location, or their maintainers places You in breach by
+    itself.
```

### `11.3(g)`

```diff
--- rc3/11.3(g)
+++ rc4-draft/11.3(g)
@@ -1,6 +1,8 @@
 (g) Separate permission. This Section does not apply to acts separately
-    authorized in writing by every rightsholder whose permission is necessary
-    for those acts, or by a person or entity authorized to grant that
-    permission. No rightsholder is required to offer separate permission, and
-    publishing or maintaining this License text supplies no such authority.
+    authorized in writing by every rightsholder whose
+    permission is necessary for those
+    acts, or by a person or entity authorized to grant that permission.
+    No rightsholder is required to offer separate permission, and
+    publishing or maintaining this License text supplies no such
+    authority.
```

### `11.6.election`

```diff
--- rc3/11.6.election
+++ rc4-draft/11.6.election
@@ -1,11 +1,17 @@
 Covered Software is compatible with Secondary Licenses unless the initial
-Contributor attaches the notice in Exhibit B. When Section 3.3 permits a
-recipient to elect a Secondary License, the elected Secondary License controls
-the recipient's distribution of that copy wherever its terms conflict with
-this License. A restriction in this License that the elected Secondary License
-does not permit does not survive that election. The recipient must preserve
-this License document and applicable provenance, copyright, attribution, and
-legal notices with the Covered Software to the extent the elected Secondary
-License permits. This Section grants no rights that a Contributor does not
-have authority to grant.
+Contributor attaches the notice in Exhibit B. When Section 3.3 permits
+combining or electing a Secondary License, the elected Secondary License
+controls both the combining distribution under Section 3.3 and any
+recipient's subsequent distribution of that copy
+wherever its terms conflict with this License. However, combining under
+Section 3.3, electing a Secondary License, or re-acquiring a copy
+through a third party does not excuse or extinguish Section 11.3 for
+Modifications that You created, commissioned, or control prior to or
+outside a downstream Secondary License election. Except as stated in the
+preceding sentence, a restriction in this License that the elected
+Secondary License does not permit does not survive a valid election. Each
+combiner or recipient must preserve this License document and applicable
+provenance, copyright, attribution, and legal notices to the extent the
+elected Secondary License permits. This Section grants no rights that a
+Contributor does not have authority to grant.
```

### `11.7(a)`

```diff
--- rc3/11.7(a)
+++ rc4-draft/11.7(a)
@@ -1,9 +1,15 @@
-(a) Required inclusion. The generic AI Coding Agent Notice in Exhibit C is
-part of this License. The initial Contributor must include a complete copy
-    in the project containing the Covered Software, preferably as
-    `LICENSE-AI-AGENT-INSTRUCTIONS.md` at the repository root. You must keep a
-    complete copy with every distribution of Covered Software in Source Code
-    Form and with every source distribution or source-location mechanism used
-    to satisfy Section 3.2 or 11.3. This inclusion requirement is a condition
-    of the copyright license as stated in Section 2.7.
+(a) Required inclusion. The generic AI Coding Agent Notice in Exhibit C
+    is part of this License. The initial Contributor must include a complete
+    copy in the project containing the Covered Software, preferably as
+    `LICENSE-AI-AGENT-INSTRUCTIONS.md` at the repository root. You must
+    keep a complete copy with every distribution of Covered Software in
+    Source Code Form and with every source archive or repository used to
+    satisfy Section 3.2 or 11.3. For a pull request or patch report
+    under Section 11.3(c)(i) or (iii) whose exact upstream base already
+    contains Exhibit C, preserving Exhibit C without deletion in the
+    reconstructed Compliance Source satisfies this Section. A printed or
+    UI pointer to a source URL under Section 3.2(a) need not embed
+    Exhibit C text if the referenced repository or archive includes it.
+    This inclusion requirement is a condition of the copyright license as
+    stated in Section 2.7.
```

### `A.text`

```diff
--- rc3/A.text
+++ rc4-draft/A.text
@@ -1,4 +1,5 @@
   This Source Code Form is subject to the terms of the FastLED
-  Reciprocal License. If a copy of the license was not distributed with
-  this file, You can obtain one at https://github.com/FastLED/license.
+  Reciprocal License, v. 1.0-rc4-draft. If a copy of the license was not
+  distributed with this file, You can obtain one at
+  https://github.com/FastLED/license.
```

### `A.selection`

```diff
--- rc3/A.selection
+++ rc4-draft/A.selection
@@ -1,3 +1,4 @@
-The initial Contributor must select the version rule and should identify the
-official project locations by adding completed lines in or near the notice:
+The initial Contributor must select the version rule and identify the
+official project locations when available by adding completed lines in or
+near the notice:
```

### `A.only`

```diff
--- rc3/A.only
+++ rc4-draft/A.only
@@ -1,2 +1,2 @@
-  License Version: FastLED Reciprocal License 1.0-rc3 only
+  License Version: FastLED Reciprocal License 1.0-rc4-draft only
```

### `A.later`

```diff
--- rc3/A.later
+++ rc4-draft/A.later
@@ -1,2 +1,3 @@
-  License Version: FastLED Reciprocal License 1.0-rc3 or any later canonical version
+  License Version: FastLED Reciprocal License 1.0-rc4-draft
+                   or any later canonical version
```

### `A.default`

```diff
--- rc3/A.default
+++ rc4-draft/A.default
@@ -1,4 +1,4 @@
-If the License Version line is omitted, "1.0-rc3 only" applies under Section
-10.2. The repository lines may be omitted only when the project has no usable
-public repository or reporting mechanism.
+If the License Version line is omitted, "1.0-rc4-draft only" applies
+under Section 10.2. The repository lines may be omitted only when the
+project has no usable public repository or reporting mechanism.
```

### `B.text`

```diff
--- rc3/B.text
+++ rc4-draft/B.text
@@ -1,3 +1,3 @@
   This Source Code Form is "Incompatible With Secondary Licenses", as
-  defined by the FastLED Reciprocal License, v. 1.0-rc3.
+  defined by the FastLED Reciprocal License, v. 1.0-rc4-draft.
```

## Affected scenarios & predicates

- `control` → `Grants.controls / controlAgreement` (§§1–2 control boundary)
- `repeat_writing` → `Remedies.cureStatus / cureStatusAgreement` (Case G (repeat/willful))

## Affected quickstart steps

- **Step 2**: `control`
- **Step 12**: `repeat_writing`
