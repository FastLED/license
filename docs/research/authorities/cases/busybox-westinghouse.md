---
id: AUTH-0004
title: BusyBox enforcement against Westinghouse
authority_type: case
jurisdiction: US-Southern-District-of-New-York
date: 2010-07-27
authority_status: default-judgment
court: United States District Court for the Southern District of New York
procedural_posture: default-judgment
precedential_weight: default-only
legal_effect: judicial-authority
licenses: [GNU GPL v2]
topics: [distribution, injunction, damages, default-judgment]
source_quality: secondary
source_url: https://sfconservancy.org/news/2010/aug/03/busybox-gpl/
original_language: English
translation_status: not-needed
last_verified: 2026-08-25
freshness_class: final-judgment
review_due: 2028-08-24
pending_docket: false
related_matter_ids:
  - PR-0001
propositions:
  - id: P1
    treatment: awarded-relief
    text: "Federal district court entered a permanent injunction against future distribution of GPLv2 BusyBox plus monetary and forfeiture relief after defendant defaulted."
    pinpoint: "No. 09-cv-10155 (S.D.N.Y. July 27, 2010), default judgment as to Westinghouse Digital Electronics"
    jurisdiction: "US-Southern-District-of-New-York"
    limit: "Default judgment entered without contested merits briefing; limited precedential weight and does not establish network-only AGPL disclosure."
  - id: P2
    treatment: requested-relief
    text: "Plaintiffs alleged consumer-electronics distribution of BusyBox without GPLv2 source and notices and sought injunctive and monetary copyright relief."
    pinpoint: "SFC 2010-08-03 summary and linked S.D.N.Y. default filings"
    jurisdiction: "US-Southern-District-of-New-York"
    limit: "Allegations accepted only by default; not a contested holding on scope over unrelated proprietary components."
---

# AUTH-0004: BusyBox enforcement against Westinghouse

## Citation and source

- *Software Freedom Conservancy, Inc. v. Best Buy Co.*, No. 09-cv-10155
  (S.D.N.Y.), default judgment as to Westinghouse Digital Electronics.
- [Software Freedom Conservancy summary and order links](https://sfconservancy.org/news/2010/aug/03/busybox-gpl/)

## Procedural posture and weight

Federal default judgment, not a contested appellate holding. It provides a
concrete example of relief entered after GPL distribution noncompliance but has
limited precedential value because Westinghouse defaulted.

## What it supports

- A court can permanently enjoin future distribution of GPL software by a
  defendant found in default and award monetary and ancillary relief.
- Continuing unlicensed distribution can be framed as conduct to stop, rather
  than as a basis to force a new commercial license.

## What it does not establish

- The result after contested merits litigation.
- A general right to compel publication for network-only AGPL use.
- That every downstream product or unrelated proprietary component must be
  disclosed.

## Key facts and reasoning

The plaintiffs alleged distribution of BusyBox in consumer electronics without
the GPL-required source and notices. After Westinghouse failed to defend, the
court entered a permanent injunction and monetary/forfeiture-related relief.

## Treatment in this repository

- Related matters: [PR-0001](../../matters/remedies/agpl-noncompliance-judicial-remedies.md)
- Recheck trigger: access to the underlying docket/order for any proposition
  more specific than the Conservancy's linked summary.
