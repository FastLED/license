# Blind SMT-LIB findings

## RC3

* Q22 requires review (7) on notice omission alone. §§2.7 and 11.7(a) expressly limit the condition to copyright, yet §5.1 terminates rights on any noncompliance. A broad reading reaches patents, while a grant-specific one preserves them. §3.4 also mentions keeping the complete notice and §2.7 makes §3.4 a condition of both grants. Distinguish omission from altering existing notices. Clarify the grants affected in §5.1 and the scope of §3.4. No litigation is assumed.
* Q23 follows §11.1 Materially Enables and Monetization Event (c), then §11.3(a). Retirement before sale does not remove a material tool from the trigger. Unknown materiality needs review only for modified tools with paid use.
* Q24 treats ordinary header inclusion as review (7). §11.2 protects independent API callers but expressly includes textual inclusion and macro expansion. §§1.4 and 1.10(b) make the file boundary decisive. Distinguish authored sketch from preprocessed output explicitly. Copied covered source establishes coverage.
* Q25 applies §§11.3(a),(c)(ii) to each version independently. Timely means by the first event's local calendar date. A sole unofficial, incomplete or late fork fails when triggered. The TOML summary's first-event shorthand needs the date convention to avoid a same-day discrepancy.
* Q26 applies §§3.3 and 11.6 only to the eligible elected copy and displaces incompatible restrictions. Q27 tests §11.7(a) solely on source distribution, assuming no other inclusion trigger. Q28 follows Exhibit C and the companion notice on safe publication. Unclear authorization means withhold (5), a guidance disposition. Q29 follows §11.7(b) and ai-policy.toml on mere reading, with no agent contract.

## A

§11.6 now preserves a restriction the elected license forbids, despite the preceding priority sentence. Q26 (1,1,1) changes from displaced to inconsistent. Requiring survival and priority together is unsatisfiable. Restore the negative survival clause.

## B

§11.3(a) moves the date from earliest to latest, at odds with §11.3(f)'s prospective remedy and ai-policy.toml. Events on days 0 and 2 for one version with complete official publication on day 1 fail the original condition but satisfy the changed date test in isolation. Later publication still cannot authorize earlier acts under (f). Restore earliest. Q25 receives a preclassified timely bit, so the separate symbolic test varies its calculation.

## C

§11.1 Materially Enables now excludes development tools retired before sale. A modified material tool that stops before a paid launch loses its sole Monetization Event (c) trigger and §11.3 duty (Q23 changes 2 to 0). Retain the original explicit inclusion for such tools.

## Run notes

Use Z3 4.16.0 on PATH. From this directory run `cat model.smt2 checks.smt2 | z3 -in -smt2`. The first two counterexample searches exhaust P1–P4 (35 distinct inputs), then two satisfiable controls establish active and private cases. E1 adds 48 assignments. All three disagreement searches returned unsat. T1, T2, A1 and retirement counterexample searches also returned unsat. C1/C2 require both publication and its negation, C3/C4 both restored and terminated at day 31, C5/C6 both distribution and its absence. All three failed satisfiability. Removing C2, C3 and C5 respectively made each satisfiable with its Boolean true. The last three variant checks returned unsat, sat (0,1,2), sat (1). These are checks on hand interpretations, with no automatic extraction from prose.

Headless `echo '[[1,1,0,0,0,0,0,0],[28,-1,0,0,0,0,0,0]]' | uv run python adapter.py` gave [1, 5] in 88 ms. A separate 83-row Cartesian pilot through solve took 91 ms including uv startup. Final symbolic batch took 29 ms. Single local observations, no retries, installation excluded. 71 model lines, 120 check lines, 30 transport lines. About two minutes of implementation and checks including reading, no paid service required by the runner. No token or monetary telemetry. Input domains assumed valid, T2 absent notice treated as existing violation (4), A2 rejection immaterial given surviving material, L7 only the supplied fragments. Q30 reserved.
