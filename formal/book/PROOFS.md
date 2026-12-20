# What the full-document checker proves

Run `uv run python -m formal.generate --check` from the repository root
with the [pinned Lean toolchain](../README.md#reproduce-from-the-repository-root).
See [Rules.lean](Rules.lean) for the typed edition and proofs and
[Export.lean](Export.lean) for the protocol.

## Agreement for RC3

Thirteen Lean theorems quantify over the inputs to the indicated projections.
They compare the interpretation of the edition's fields with the existing
model. They do not establish that the model exhausts any section.

| Source | Fields | Book theorem | Maintained comparison |
| --- | --- | --- | --- |
| §1.14 | control, ownership | controlAgreement | [controls](../Grants.lean) for management power or ownership above 5,000 basis points |
| §2.2 | grant | grantAgreement | [grantEffective](../Grants.lean) at or after that Contributor's first distribution, with offer and authority |
| §2.7 | track | trackAgreement | [grantConditions](../Grants.lean) distinguishing shared distribution conditions from copyright-only conditions |
| §3.2(a) | source, charge | deliveryAgreement | [executableTerms](../Distribution.lean) including §3.1 source terms and price no higher than cost |
| §5.1 | notice, cure | cureAgreement | [firstCure](../Remedies.lean) for first non-willful failure, with observation date and optional notice |
| §5.3 | survival | survivalAgreement | [survives](../Remedies.lean) for valid end-user grants strictly before termination |
| §10.2 | omitted | versionAgreement | [versionAllowed](../Grants.lean) including received-version default. Omission still fails the separate statement duty |
| §11.3(a) | boundary, choice, route | initialAgreement | [assess](../Reciprocity.lean) via the [deadline pilot](../spike/Clause.lean) and §11.3(c) route predicates |
| §11.3(c)(ii) | fork | forkAgreement | [qualifies](../Reciprocity.lean) for a fork, including public access, complete source, official upstream and exact base |
| §11.3(d,e) | interference | availabilityAgreement | [continuity](../Reciprocity.lean) for a classified loss, including unknown awareness |
| §11.3(g) | holders, delegated | permissionAgreement | [underAuthority](../Reciprocity.lean) via the [act-specific pilot](../spike/Permission.lean) for ordinary, all-holder or delegated written, and unresolved authority |
| §11.6 | election | electionAgreement | [displaced](../Reciprocity.lean) for eligible recipient distribution, Exhibit B, election and conflict |
| §11.7(a,b) | inclusion, agent | dutyAgreement | [noticeDuty](../Notice.lean) for the supplied role, delivery kind and notice integrity |

Lean reports standard propositional extensionality for trackAgreement,
forkAgreement, permissionAgreement
and dutyAgreement and no axiom dependencies for the other nine. Neither
pilot's assessment instructions enter the instrument. The prior
[clause map](../coverage.md) records further assumptions and model limits.

## Recovery and falsification

Lean exports twenty ordered records. The [compiler](compiler.py) recovers
their values from the generated text using the [grammar](grammar.py).
The checking direction accepts compact JSON with sorted keys, exactly one
string id and string value per record and no extra fields. The verifier
reconstructs a typed Rules value, requires its canonical encoding to match
the received records in order and accepts only with a proof that this value
equals the edition. It never substitutes the expected policy for a missing
field. Eight malformed payloads and one successful round trip are compile-time
regression checks.

Eighteen fields have alternative values with concrete distinguishing inputs
in Rules.lean. For example, changing “more than” to “at least” reverses the
ownership test at exactly 50 percent without management power. Two references
have exactly one permissible target each. The compiler checks one altered
reading per field. The verifier rejects alternative policy values by typed
inequality and unsupported targets during decoding.

The parser, transport and natural-language interpretation have finite checks,
not a universal equivalence theorem. Reviewed text and references outside
these slots depend on separate inventory and comparison checks. Real authority,
event classification, receipt of notice and completeness of a surviving copy
are supplied facts. The [scenario suite](SCENARIOS.md) exercises interactions
across provisions. Legal review remains separate.
