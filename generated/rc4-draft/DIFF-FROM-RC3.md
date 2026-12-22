# Edition diff: `rc3` → `rc4-draft`

## Backwards compatibility

- Status: **PASS**

## Lean rule changes

No Lean normative rule values changed.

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

### `3.3.larger`

```diff
--- rc3/3.3.larger
+++ rc4-draft/3.3.larger
@@ -2,10 +2,9 @@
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
+Section 11.6 controls conflicts following that election.
```

### `11.1(ii)`

```diff
--- rc3/11.1(ii)
+++ rc4-draft/11.1(ii)
@@ -1,7 +1,8 @@
 (ii)  bona fide teaching, learning, scholarship, academic research,
-      classroom demonstration, or public discussion, review, or depiction of
-      the software in social media or other media, even when an institution
-      charges tuition, participants receive salaries, or the activity receives
-      general sponsorship or advertising revenue, provided the activity does
-      not sell or provide for consideration usable Modified Covered Software,
+      classroom demonstration, or public discussion, review, or depiction
+      of the software in social media or other media. This exclusion
+      applies even when an institution charges tuition, participants
+      receive salaries, or the activity receives general sponsorship or
+      advertising revenue. However, it does not apply if the activity
+      sells or provides for consideration usable Modified Covered Software,
       access to it, or a non-educational commercial product, service, or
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

### `11.3(e)`

```diff
--- rc3/11.3(e)
+++ rc4-draft/11.3(e)
@@ -1,13 +1,14 @@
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
+(e) Third-party interference. This paragraph applies if a submission made
+    under Section 11.3(c) is blocked, removed, or rendered inaccessible by
+    a person other than You, is rejected so that the complete material
+    cannot remain Publicly Available, or becomes unavailable with its
+    official location or host for reasons outside Your control. In
+    that case, You remain compliant by republishing the same complete
+    material at another Publicly Available location within
+    thirty (30) days after becoming aware of the interference or
+    unavailability. Rejection or closure does not require republication
+    while the complete material remains Publicly Available. There is no
+    breach during that outside-control window. No act or omission of the
+    license-text repository, an Upstream Repository, an Official Reporting
+    Location, or their maintainers places You in breach by itself.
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

No Lean scenario verdicts affected by rule parameter changes.

## Affected quickstart steps

No quickstart decision branches affected.
