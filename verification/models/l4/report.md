# L4 blind run for issue 33

I used the supplied protocol, scope sheet, LICENSE at
`0b03e5660da1e860c1173d0d593eba95a5b104e6`, notice, TOML, and A/B/C texts.
These are engineering interpretations for the supplied facts. Defects below
come from manual reading and comparing texts. L4 evaluates the rules entered
by hand. It did not extract them or discover changes in natural language.

## Original RC3

* **Q22, §§2.1(b), 2.7, 5.1 and 11.7(a).** An otherwise compliant distributor
  omits only the generic notice. The copyright-only condition and express
  patent exclusion support retaining patent rights. Automatic termination
  of rights for failure to comply with any term suggests loss of both grants.
  This is an unresolved scope question (7), distinct from the definite
  notice violation in Q27 (4). No omission gives 0 on Q22. Clarify whether
  §5.1 terminates only the affected grant.
* **Q23, §11.1 Materially Enables and Monetization Event (c), §11.3(a).**
  A modified internal build tool substantially used in developing a paid
  offering triggers publication even if retired before sale (2). Incidental
  use or no paid offering gives 0. Uncertain materiality gives 7 only when
  it matters. The paid fact includes entitlement to consideration.
* **Q24, §§1.4, 1.7, 1.10(b), 11.1 and 11.2.** A separate sketch calling
  APIs via an ordinary include could be independent as authored, yet the
  preprocessed unit contains text from a covered header. The inclusion and
  macro language does not specify the stage for testing file contents (7).
  Clarify which artifact to inspect. Actual copying gives 2 even with an
  include. Separate calls without either fact give 0.
* **Q25, §§11.3(a), (b), (c)(ii), (f).** A matching complete official fork
  timely available gives 3 for a modified monetized version. Missing any
  one requirement gives 4. Timely is preclassified by local calendar date
  for that version's first event, not a UTC instant. No fallback is in scope.
* **Q26, §§3.3 and 11.6.** Only a permitted election and actual incompatibility
  displace the restriction on that copy's distribution. Q27 covers only the
  source distribution branch of §11.7(a), with other mechanisms out of scope.
* **Q28–29, §11.7(b), Exhibit C, companion notice and TOML [notice].**
  For a safe patch I encode explicit operator confirmation as operational
  permission (1), absent or unclear approval as do not publish (5). The
  guidance uses “should” for abstention. This is an operating decision.
  Reading alone creates no contracting party (0) and the instructions
  impose no additional license condition.

## A.txt

**§11.6, Q26.** With eligibility, election and incompatibility all true,
the changed survival sentence keeps the restriction (2 instead of 0),
contradicting the preceding priority given to the elected license. Review
is needed if both sentences are retained. No change without election.
Restore non-survival of incompatible restrictions for the elected copy.

## B.txt

**§11.3(a), related §11.3(f) and TOML [monetization].** For the same version
sold on days 1 and 3 with its complete source first posted on day 2, the
changed latest-event test now appears satisfied (3 instead of 4) when
reassessed on day 3. The original first-event deadline was missed. The
changed test conflicts with the first-event summary and cannot resolve
earlier unlicensed acts under (f). Restore earliest event per version.
One sale is a negative control. Q25 has a precomputed timely bit, so changing
the deadline requires reprojecting the history. Fixed Q25 inputs alone
cannot expose this defect.

## C.txt

**§11.1 Materially Enables, Monetization Event (c), §11.3(a), Q23.**
For a modified tool substantially used then retired before the resulting
offering sells, the new express exclusion removes the only internal-use
trigger (2 becomes 0). A still-used substantial tool remains covered by
the general definition. Restore express inclusion through retirement.

## Native checks

Use Linux with l4 1.7.117 (d5d1d05) and Z3 4.15.4 on PATH. From this
directory run

```sh
l4 check model.l4
l4 prove pilot.l4
l4 verify model.l4
l4 coverage model.l4 --decision p3 --decision possible --all
uv run python sweep.py
printf '[[9,1,1,0,0,0,0,0],[10,0,1,0,0,0,0,0],[11,1,1,0,0,0,0,0],[7,2,2,-1,2,0,0,0]]' | env -u DISPLAY -u WAYLAND_DISPLAY uv run python adapter.py
```

The headless smoke returned `[6, 11, 10, 3]`. All 16 symbolic assertions
proved and 10 concrete checks held (0.72 s). L4 unfolds imported rules
without checking possible raised errors there. The model uses total
arithmetic and comparisons. The propositional verifier reported no findings
in three Boolean decisions and skipped five numeric ones. Coverage for
P3 and possible witnessed all 8 + 4 condition combinations (0.14 s).
Some generated witnesses use out-of-domain numbers. The separate sweep
uses only protocol values.

* **C1/C2** require publication and require its negation. With both enabled
  no publication state works (6). Removing C2 permits publication (11).
* **C3/C4** force both terminated and restored on day 31 (6). Removing
  permanence permits the restored state (11).
* **C5/C6** require private status and distribution implying non-private.
  The exception is unreachable (10). Removing the private prerequisite
  allows a distributed case (11).

The shared Boolean satisfiability test enumerates both states. The solver
proves neither works for (1,1) and the evaluator checks the three mapped
results and repaired controls. These constraints were explicitly modeled.

The sweep exercises all finite slot products for Q1–6 and Q9–29. It checks
each claimed outcome occurs and no other code occurs. Q7 adds 150 combinations
of two versions, distribution 0–2 and source slots -1 through 3. Q8 adds 96
combinations including absent notice, previous attempts, both boundaries
and one second past. With no notice a first violation remains violated (4).
The sweep tests non-vacuity, not independent row-by-row accuracy. Q13 treats
complete survival as decisive on the available channel, even after rejection.
Q14 assumes a non-subsidiary is the parent. Q15–21 use only coverage.md.

## Effort and limitations

One implementer, roughly four minutes through model freeze plus reporting.
The CLI and solver were already staged. No cloud service was used for
evaluation. Dollar and token charges were unavailable. Initial retries
included a commented export marker and three rejected multiline conditional
layouts before using BRANCH. No failed proof or scoring feedback drove edits.
The native batch prototype took 72.85 s on 552 rows and reached about 1.9 GB
RSS. Switching to native #EVAL in chunks of 512 took 1.73 s on the same
host with matching per-question histograms. These are individual local
measurements. The final standard-library adapter needs /dev/stdin and the
native CLI. It serializes integers and parses results only. The model assumes
valid protocol domains, preselected facts and resolved event projections.
Only Q1–29 are implemented. The fallback 7 is outside the trial domain.
