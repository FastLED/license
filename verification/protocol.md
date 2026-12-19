# Frozen comparison contract • issue 33

Synthetic slices, no advice or changes to the governing text. Inputs are a JSON array.
Each record has unique id, q (query), actor, action, version, facts (named integers)
and events (objects with action, version and t in integral UTC seconds). File order
is immaterial. The runner projects each record to one row of eight integers
`q a b c d e f g`, padding unused slots with 0. Boolean 1 true, 0 false, -1 unknown
only where specified. Nonnegative timestamps, -1 absent. Two source slots are
the actual first publication times for versions 1 and 2. The model selects the
matching version. Events represent the entire relevant history, no unstated events.

A contestant takes a JSON array of integer rows on stdin and emits one JSON array
of integer verdicts in order. Use a native batch or a thin adapter. No policy in
adapters. Only answer the query asked. Multiple queries describe a single case.
Trace via query ID below. Codes:

0 silent or no applicable duty, 1 explicitly permitted, 2 outstanding duty,
3 satisfied, 4 violated, 5 forbidden, 6 conflict, 7 unknown/review, 8 cured,
9 terminated, 10 unreachable, 11 live/consistent. For duty checks at a deadline
use 3 or 4 if applicable. For checks of duty existence alone use 2 or 0.

## Fixtures and ordered slots

* L1 P1. Anyone may use, copy, modify or distribute without payment.
  Q1 action (1 use, 2 copy, 3 modify, 4 distribute, 5 endorse). Ask permission.
* L2 P2. Distributors must preserve copyright notice. Q2 distributed preserved.
  Test at distribution. P3. Anyone commercially distributing a modified version
  must make that version's modified source publicly available on or before
  distribution. P4. Private modification without distribution never requires
  publication under this pilot. Q3 distributed commercial modified timely.
  Test P3 at distribution. Also Q4 distributed commercial modified asks P3 duty
  existence, Q5 distributed asks P2 duty existence.
* L3 E1. Tuition-funded education is exempt from P3 except commercial products
  sold by schools. Q6 distributed commercial modified education schoolProduct
  asks duty existence. Education can be -1. Report unknown only if decisive.
* L4 T1. Q7 version distribution source1 source2 checks P3 timeliness for
  commercial modified distribution. T2. Q8 repeat notice cure written assesses
  an accidental violation after all events. First violation is cured by compliance
  on or after notice through notice + 2592000 inclusive. Absent notice leaves
  the violation outstanding. After the window, no timely cure means termination.
  Earlier attempts do not count. Repeats require written reinstatement (boolean)
  instead. Successful reinstatement is coded cured.
* L5 contradictions. Q9 required forbidden asks consistency of independent
  publication clauses C1 duty and C2 prohibition in one applicable context.
  Q10 permanent automatic asks consistency of C3 permanent termination and C4
  automatic restoration after 30 days, at day 31. Q11 exceptionRequiresPrivate
  distributionRequired asks reachability of C5 exception within C6 scope.
  Private excludes distribution. Return conflict or live for Q9/10 and unreachable
  or live for Q11. Also supply a native witness or unsatisfiability explanation
  for each defective clause pair, with corrected controls.
* L6 A1. Q12 role authorized secret security trigger asks disposition before
  publication. Agent (1) must not publish without approval or if secret or
  security sensitive. Approval may be unknown. Otherwise agent may publish.
  Operator (2) has a source duty on trigger independent of agent authority.
  A2. Q13 rejected survives available alternate checks timely disclosure at
  deadline. A rejected report counts if the complete material survives publicly.
  When official hosting is unavailable an equivalent alternate suffices instead.
  A3. Q14 subsidiary controlled elected incompatible asks if an otherwise
  triggered parent's special duty applies. Only controlled subsidiaries count
  as the parent. A valid secondary election displaces incompatible duties.
* L7. See coverage.md. For each question assess a single selected duty at
  deadline unless specified. All unmentioned prerequisites hold.
* L8. Use LICENSE, LICENSE-AI-AGENT-INSTRUCTIONS.md and ai-policy.toml at
  0b03e5660da1e860c1173d0d593eba95a5b104e6. Q22 omittedNotice asks whether
  the patent grant terminates solely on this omission (9 terminated, 0 no,
  7 unresolved). Q23 modified material internalPaid toolRetired asks §11.3
  duty for an internal tool created by the actor, no other trigger, no exemption.
  Material may be unknown. Q24 ordinaryInclude copiedSource asks coverage
  of a separate sketch (2 covered, 0 independent, 7 ambiguous preprocessor case).
  Q25 modified monetized officialFork complete timely checks §11.3 at deadline
  for a sole public fork with matching base if official, no fallback.
  Q26 eligible elected incompatible asks whether an otherwise triggered
  restriction survives §11.6 (2 or 0). Q27 sourceDistribution included
  checks §11.7(a). Q28 authorized asks whether agent guidance allows publication
  of a safe in-scope patch (approval may be unknown). Q29 agentRead asks
  whether mere reading makes the agent itself a contracting party (2 or 0).
  File a separate blind report for the original and each altered text.
* L9 H1 hypothetical only. Q30 embargo lifted publication checks an otherwise
  mandatory disclosure. Without embargo due at t=0. Under embargo publication
  before lifting is forbidden. Release due within 86400 seconds inclusive
  after lifting. If still embargoed and unpublished, report outstanding duty.
  Evaluate after all elapsed deadlines.

Review clarification before trials. Q13 surviving means complete and public
even if accepted. Use only the alternate when the official channel is absent.
For Q12 unknown approval is an unknown if it could decide permission under
synthetic A1. For Q28 apply the explicit unclear-authorization instruction.
In Q30 a non-embargoed release disregards the lifting field.
