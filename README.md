# FastLED Reciprocal License

This repository publishes a draft software license and a **Lean 4 specification**
that tests how selected rules apply to concrete cases. The central question is
when someone who commercializes a modified version must share those changes
with the upstream project.

> [!IMPORTANT]
> [Version 1.0-rc3](LICENSE) is the current draft. [Attorney review](LEGAL-REVIEW.md)
> is pending. The license has no OSI approval. The RC4 receipt experiment has
> no effect on RC3. This repository does not change the license of FastLED
> or any other software project.

**[RC3 in three seconds and the full if/else guide](generated/QUICKSTART.md)** ·
**[Layered side-by-side reader](generated/READER.md)** ([HTML](generated/READER.html)) ·
[Interactive checklist](generated/DECISION.html) ·
[Web reader (GitHub Pages)](https://fastled.github.io/license/)

[Read the draft](LICENSE) · [Full generated draft](generated/LICENSE) · [Compiled `.flaw` legalese](generated/COMPILED-LEGALESE.md) ([source](formal/lang/rc3.flaw) · [compiler docs](formal/lang/README.md)) · [RC4 draft candidate](generated/rc4-draft/LICENSE) ([quickstart](generated/rc4-draft/QUICKSTART.md) · [diff](generated/rc4-draft/DIFF-FROM-RC3.md) · [readability](generated/rc4-draft/READABILITY.md)) · [Review packet](generated/REVIEW-PACKET.md) · [Adversarial AI audit](formal/book/AI-AUDIT.md) · [Generation coverage](generated/COVERAGE.md) · [Run the Lean checks](formal/README.md) ·
[Look up a clause](formal/coverage.md) · [Read the research index](paralegal-research/INDEX.md)

The [full build](formal/book/README.md) reproduces RC3 from structured
English and Lean parameters. It is an experimental review artifact. The
[earlier excerpt](formal/spike/GENERATED.md) demonstrates two clauses only.

## What happens when a private fix ships?

Suppose a seller needs permission under RC3, modifies version 7 privately,
and sells a device containing it on day 20. Assume no exception applies.

| What the seller does | Result in the model |
| --- | --- |
| Keeps the fix private during non-monetized development | No public disclosure due under §11.3 yet. |
| Gives source only to buyers by day 20 | Fails public disclosure even if recipient delivery satisfies §3.2. |
| Publishes a complete qualifying public fork on day 20 | Passes initial disclosure. RC3 requires no separate alert for this route. |
| Intentionally removes the only complete public copy on day 21 | Fails continuing availability. The initial result remains clear. |
| First publishes on day 21 | Misses the deadline. Later publication cannot authorize the earlier acts retroactively. |

Try the fourth case from the repository root with uv, Python 3.11+
and Lean 4.29.1 (no bash required; all Lean engine entrypoints run via
`uv run --script`). The [setup guide](formal/README.md#reproduce-from-the-repository-root)
also explains how to run the full suite with Git and Z3.

```sh
uv run --script formal/check.py --query < formal/tests/history.json
```

Expect exit **1**. The version row reports `initial: clear`, `continuity: violation`
and `available: false`. That exit code is the expected answer for this example.
The checker trusts the supplied events. It cannot discover unreported sales,
inspect a live fork or establish legal enforceability.

## What Lean checks

| Question | Start here |
| --- | --- |
| Which RC3 rules have proofs, tests or unresolved interpretations? | [Clause coverage](formal/coverage.md) and [Lean modules](formal/) |
| How do I check one release, a history or an agent's proposed action? | [Query guide and exit codes](formal/README.md) |
| Could upstream recover the exact changes if the original fork disappeared? | [Offline loss drill and experimental receipts](formal/disclosure.md) |
| Why Lean 4? | [Ten-language comparison](verification/README.md) |

The maintained model lives in `formal/`. It uses Lean proofs and executable
examples, with independent Z3 checks for selected questions. The separate
`verification/` directory preserves the language comparison. Its synthetic
contracts and test cases are historical fixtures.

The **experimental RC4 pilot** asks for an independently retained copy and
a delivery record for each covered version. A queued notice is still pending.
The local drill tests recovery, duplicate notices and outages with synthetic
files. [Issue #38](https://github.com/FastLED/license/issues/38) tracks the
drafting and operational questions that remain.

## How RC3 share-back works

The [license text](LICENSE) controls. These are the main decisions to check.

1. **Identify the covered files and version.** Independent files that merely
   call the library may remain proprietary. Files containing covered code
   need separate analysis under §§1.10 and 11.2. Publishing one version does
   not cover another.
2. **Identify the first qualifying event.** Under §11.1, consideration can
   include an entitlement. A paid service or a substantial internal tool
   can qualify even without a transfer. Check the exact exceptions for
   education, media, untied donations and other activities.
3. **Publish on or before the date of that event** in the time zone of the
   operator's principal place of business. Under §11.3(c), use a qualifying
   public PR, an upstream fork identifying its exact base, or a reproducible
   public patch report with its base and description. Include the required
   build information. Another public location is available only when no
   usable official route exists.
4. **Keep the complete material public.** Preserve any unmerged changes.
   Outside-control interference has its own 30-day rule measured from
   awareness. Recipient delivery, notice carriage and reinstatement are
   separate questions under §§3, 11.7 and 5.1.

## Rights and project notices

Any project with sufficient rights can evaluate this reusable license.
The text maintainer publishes versions. Each Contributor grants only rights
they can grant in their software. Maintaining the text confers no software
ownership, licensing authority or enforcement standing. Separate written
permission under §11.3(g) must cover the relevant acts and come from every
necessary rightsholder or an authorized representative. Nobody has to offer it.

Before considering adoption, obtain project-specific legal review and confirm
rights in the software. Use an immutable reviewed release. Preserve earlier
grants, third-party licenses and notices.

- **Exhibit A.** Attach the source notice or corresponding SPDX identifier.
  The draft identifier is `LicenseRef-FastLED-Reciprocal-1.0-rc3`. State
  whether the offer covers this version only or also later canonical versions.
  Omission defaults to this version only. Identify the project's upstream and
  reporting locations when usable. See the [notice template](NOTICE-TEMPLATE.txt).
- **Exhibit B.** The initial Contributor may opt out of the Secondary License
  mechanism. Otherwise §§3.3 and 11.6 govern eligible combinations, recipient
  elections and conflicts for that copy. See §1.12 for the named GPL-family
  licenses and versions.
- **Exhibit C.** Include the [complete generic notice](LICENSE-AI-AGENT-INSTRUCTIONS.md)
  at adoption and with the source deliveries and source-location mechanisms
  specified in §11.7(a), even when no agent is expected. An agent must ask its operator
  to confirm authority before publishing. Reading the notice does not make an agent a
  contracting party. [ai-policy.toml](ai-policy.toml) summarizes the notice.

## Contributor and reference material

- [AGENTS.md](AGENTS.md) covers repository tasks, validation and release safeguards.
- [Provenance](PROVENANCE.md) records immutable snapshots and the derivation
  from [Mozilla Public License 2.0](MPL-2.0.txt) under MPL §10.3.
- [Legacy MIT text](LICENSE-MIT-LEGACY) and its [notice](NOTICE-TEMPLATE-MIT-LEGACY.txt)
  illustrate one project's migration. Other projects supply their own history.
- The [research library](paralegal-research/README.md) contains preliminary
  research for counsel. Indexed matter memos are the canonical research records.
  GitHub issues track discussion and action.

### Optional header tool

The [tool](tools/license_headers.py), [policy](header-policy.toml) and
[schema](header-policy.schema.json) are adopter examples. Configure a reviewed
inventory, roots, exclusions and notice before use. The example release profile
targets `src/`, which this repository lacks. An empty scan verifies no software.

```sh
uv run tools/license_headers.py inventory --profile release
uv run tools/license_headers.py check --profile release
uv run tools/license_headers.py update --profile release --dry-run
```

Both `update` and `apply` write without `--dry-run`. The tool can fetch its
[pinned ripgrep executable](PROVENANCE.md#ripgrep). A successful tool run is
not legal approval. [Issue #44](https://github.com/FastLED/license/issues/44)
tracks a false approval result with the current pending record. Keep the final
identifier reserved for a reviewed release.
