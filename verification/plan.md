# Preregistered benchmark

Root coordinates and judges. Two independent reviewers authored one.py and
two.py from the protocol without sharing results. A third designed hidden
inputs and three altered texts. Freeze their digests before giving separate
implementers only the protocol, source texts and tool assignments.
Reviewers differed on Q13 when accepted material disappears. The judge
requires continuing public availability at deadline. Preserve both readings.
Enumerate inputs deterministically (no randomness, seed 33 if sampling).
Freeze submissions before revealing any key. Keep initial errors.

Linux x86-64. Per process 120s replay, 8 GiB working budget, 2 GiB download
budget per candidate, 15 min setup per candidate. Use Nixpkgs narHash
sha256-u6z9VTZA4Kf3RkHQo9sQI7NI4Ei/uiU9vrMqOiwWP1Y= for Lean 4.29.1,
Z3 4.16.0, Clingo 5.8.0, TLA+ 1.7.4, Alloy 5.1.0, JDK 21.0.12+8,
Isabelle 2025-2. Charter 69c55ff3, LegalLean 629d404f, L4 build 117,
Catala 1.3.2, Symboleo checker ad00fce2, Stipula e42f6864, Blawx 6a717b19,
DALICC f6716502. For unversioned projects record source revision before
testing. Document lack of installable releases. Screen with native headless
smoke and clean repeat, then pilot. Require automatable native execution
and a reproducible batch interface for progression.

## Points (no credit for missing evidence)

* 20 times fraction of unique scenario rows correct. Unattempted rows fail.
* 15 times fraction of L5 clause pairs with witness/explanation and
  all controls correct. Critical pairs Q9, Q10 and Q11 must all pass.
* 15 proof strength. 5 for native exhaustive pilot verification with
  non-vacuity, 5 for checked symbolic properties beyond samples, 5 for
  independent kernel checking without admissions.
* 10 times fraction of non-equivalent mutations detected. Count six model
  mutations (AND/OR, must/may, deadline, exemption, actor, grant) plus
  three text mutations with reviewed effects.
* 10 times fraction of Q1–30 fully supported natively.
* 8 readability. Two each for clause IDs, meaningful names, documented
  assumptions and a trace from verdict to clause.
* 7 efficiency. Two per first-pass success on pilot, adversarial and RC3
  suites, one for no manual intervention. Log resource and token data
  separately where available.
* 5 maintenance. Two for isolated L9 edit, two regression-free, one for
  explaining change in under five minutes.
* 5 reproducibility. One each for pins, clean install, offline replay,
  usable diagnostics and structured output.
* 5 ecosystem. One each for public source, explicit license, versioned
  releases, public reference manual and automated upstream tests.

Apply issue 33 hard gates before ranking. Tie-break on missed hidden defects
then change cost. Retain an independent verifier for distinct demonstrated
coverage worth its costs. A solver check over finite inputs does not establish
universal equivalence. No adoption or enforceability claim.
