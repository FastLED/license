# What the full-document checker proves

Run `uv run python -m formal.generate --check` from the repository root
with the [pinned Lean toolchain](../README.md#reproduce-from-the-repository-root).
See [Normative.lean](Normative.lean) and [Rules.lean](Rules.lean) for the typed
normative IR, edition parameters and proofs, and [Export.lean](Export.lean) for
the protocol.

## Agreement for RC3

Twenty-seven Lean theorems (13 in [Rules.lean](Rules.lean) and 14 in
[Normative.lean](Normative.lean)) quantify over the inputs to the indicated
projections. They compare the interpretation of the edition's 41 exported
normative fields with the maintained Lean model. They do not establish that the
model exhausts any section.

| Source | Fields | Book theorem | Maintained comparison |
| --- | --- | --- | --- |
| §1.14 | control, ownership | controlAgreement | [controls](../Grants.lean) for management power or ownership above 5,000 basis points |
| §2.2 | grant | grantAgreement | [grantEffective](../Grants.lean) at or after that Contributor's first distribution, with offer and authority |
| §2.3(a–c) | patent_removed, patent_combo, patent_absent | Normative.patentScopeAgreement | [patentScope](../Grants.lean) for removed-code, external-combination and independent-infringement exclusions |
| §2.7 | track | trackAgreement | [grantConditions](../Grants.lean) distinguishing shared distribution conditions from copyright-only conditions |
| §3.1 | source_restrict | Normative.sourceTermsAgreement | [sourceTerms](../Distribution.lean) forbidding restrictions on recipients' Source Code Form rights |
| §3.2(a,b) | source, charge, exec_rights | deliveryAgreement, Normative.execRightsAgreement | [executableTerms](../Distribution.lean) including §3.1 source terms, cost ceiling and preserved source rights |
| §3.4 | notice_alter | Normative.noticeChangeAgreement | [noticeChange](../Distribution.lean) forbidding substantive notice alteration |
| §4(b) | impossibility_nda | Normative.impossibilityAgreement | [impossibility](../Distribution.lean) excluding private confidentiality contracts from statutory impossibility |
| §5.1 | notice, cure, repeat_writing | cureAgreement, Normative.cureStatusAgreement | [firstCure](../Remedies.lean) and [cureStatus](../Remedies.lean) for first non-willful cure windows and repeat/willful writing |
| §5.2 | patent_defenses, patent_scope_term | Normative.patentTerminationAgreement, Normative.contributorStatusAgreement | [patentTermination](../Remedies.lean) and [contributorStatus](../Remedies.lean) for defensive exclusions and all-Contributor termination |
| §5.3 | survival | survivalAgreement | [survives](../Remedies.lean) for valid end-user grants strictly before termination |
| §10.2 | omitted | versionAgreement | [versionAllowed](../Grants.lean) including received-version default. Omission still fails the separate statement duty |
| §10.4 | incompat_attach | Normative.incompatNoticeAgreement | [incompatibilityNotice](../Grants.lean) requiring Exhibit B carriage |
| §11.1 | service_material, internal_material, funding_material, exclusions_polarity | Normative.triggerAgreement | [trigger](../Reciprocity.lean) for materiality requirements and statutory exclusions (i)–(iii) |
| §11.3(a) | cond_polarity, boundary, choice, route | initialAgreement, Normative.conditionNecessityAgreement | [assess](../Reciprocity.lean) via the [deadline pilot](../spike/Clause.lean), necessity polarity and §11.3(c) route predicates |
| §11.3(c) | fork, patch_desc, fallback_guard | forkAgreement, Normative.qualifiesAgreement | [qualifies](../Reciprocity.lean) for fork exact base, patch description and official-route fallback guard |
| §11.3(d,e) | withdraw_prohibit, interference | availabilityAgreement, Normative.withdrawalAgreement | [continuity](../Reciprocity.lean) for intentional withdrawal prohibition and 30-day outside-control window |
| §11.3(g) | holders, delegated | permissionAgreement | [underAuthority](../Reciprocity.lean) via the [act-specific pilot](../spike/Permission.lean) for ordinary, all-holder or delegated written, and unresolved authority |
| §11.6 | election | electionAgreement | [displaced](../Reciprocity.lean) for eligible recipient distribution, Exhibit B, election and conflict |
| §11.7(a,b) | inclusion, agent | dutyAgreement | [noticeDuty](../Notice.lean) for the supplied role, delivery kind and notice integrity |
| Exhibit C | agent_confirm, agent_secrets | Normative.adviseAgreement | [advise](../Notice.lean) for operator confirmation and confidentiality withholding |

Lean reports standard propositional extensionality (`propext`) for
`trackAgreement`, `forkAgreement`, `permissionAgreement`, `dutyAgreement`,
`Normative.contributorStatusAgreement`, and `Normative.adviseAgreement`, and no
axiom dependencies for the other twenty-one theorems. Neither pilot's
assessment instructions enter the instrument. The prior [clause map](../coverage.md)
records further assumptions and model limits.

## Recovery and falsification

Lean exports forty-one ordered normative records. The [compiler](compiler.py)
recovers their values from emitted English alone using the [grammar](grammar.py)
without consulting the RC3 byte-hash oracle. The checking direction accepts
compact JSON with sorted keys, exactly one string id and string value per
record and no extra fields. The verifier reconstructs a typed `Rules` value
(including `Normative.Ir`), requires its canonical encoding to match the
received records in order and accepts only with a proof that this value equals
the edition. It never substitutes the expected policy for a missing field.

Thirty-nine fields have alternative values with concrete distinguishing inputs
in [Normative.lean](Normative.lean) and [Rules.lean](Rules.lean). Two
references (`source`, `route`) have exactly one permissible target each. The
compiler checks one altered reading per field and rejects every mutation in
Lean even when the frozen RC3 baseline is absent.

Pure legal prose and disclaimer sections (§§2.5, 6, 7, 8, 9, 10.3, 11.5) are
explicitly classified as `prose` rather than artificially formalized. Real
authority, event classification, receipt of notice and completeness of a
surviving copy remain supplied facts. Legal review remains separate.
