# FastLED Reciprocal License

**A file-level reciprocal open-source license built for the age of AI coding
agents — authored as compilable, formally verified legal logic.**

> [!IMPORTANT]
> **Draft status:** [Version 1.0-rc3](LICENSE) is the current pinned draft.
> [Attorney review](LEGAL-REVIEW.md) is pending and the license does not have
> OSI approval. The experimental RC4 receipt pilot ([#38](https://github.com/FastLED/license/issues/38))
> does not alter RC3. This repository publishes reusable license text only — it
> does **not** relicense FastLED or any other software project.

---

## The License in 10 Seconds

| What you are doing | What the license requires |
| --- | --- |
| **Using the library unchanged** (even in a commercial product or SaaS) | **No public posting.** Your own application/firmware files stay proprietary. Follow normal MPL-style notice & source-access rules when shipping copies (§§3.1–3.4, §11.7). |
| **Modifying the library privately** (hobby, R&D, academic research, evaluation) | **Stay private** while non-monetized (§11.1(i–iii)). Private development is your window to prepare compliance. |
| **Commercializing modified library code** (shipping a device, running a paid/hosted service, or using a modified tool internally to deliver a commercial product) | **Share the modified library source back upstream** (via PR, public fork, or reproducible patch) **on or before** first monetization (§11.3) — while keeping your independent application files proprietary (§11.2). |

---

## Start Here

| If you want to… | Open this |
| --- | --- |
| **Read interactively in your browser** (zero download) | **[Web Reader (GitHub Pages)](https://fastled.github.io/license/)** · [Layered Side-by-Side Reader](https://fastled.github.io/license/READER.html) · [Interactive Checklist](https://fastled.github.io/license/DECISION.html) |
| **Get a 3-minute plain-English decision guide** | **[Quickstart (RC3)](generated/QUICKSTART.md)** · [Quickstart (RC4 Draft)](generated/rc4-draft/QUICKSTART.md) |
| **Read the legal text** | **[Pinned RC3 Draft (`LICENSE`)](LICENSE)** · [Next-Edition RC4 Draft](generated/rc4-draft/LICENSE) ([diff from RC3](generated/rc4-draft/DIFF-FROM-RC3.md) · [readability metrics](generated/rc4-draft/READABILITY.md)) |
| **Inspect the compilable `.flaw` logic & Lean proofs** | **[`.flaw` Legal Source](formal/lang/rc3.flaw)** → **[Compiled Legalese](generated/COMPILED-LEGALESE.md)** · [Compiler Docs](formal/lang/README.md) · [Lean Engine](formal/README.md) |
| **See a live adopter exemplar repo** (orphan template branch) | **[`example/adopter` branch](https://github.com/FastLED/license/tree/example/adopter)** — clean self-contained C++ library implementing `LICENSE`, `LICENSE-FAST.txt`, 2-line `src/` headers, third-party exclusions, proprietary app boundary, `.compliance/`, and CI |
| **Review legal research, redlines & adversarial AI audits** | **[Review Packet](generated/REVIEW-PACKET.md)** · [Adversarial AI Audit Log](formal/book/AI-AUDIT.md) · [Paralegal Research](docs/research/INDEX.md) |

---

## Background: Why We Are Building This

Open-source hardware and firmware ecosystems face a structural gap between
existing licenses:

- **Permissive licenses (MIT, Apache 2.0)** make commercial adoption easy, but
  companies routinely fork a library, fix critical bugs or add support for new
  hardware privately, ship commercial products, and never return a single
  improvement upstream to the maintainers who built the foundation.
- **Strong copyleft (GPL, AGPL)** creates friction for commercial firmware and
  application teams that need to keep their own product code proprietary.
- **Weak copyleft (MPL 2.0, LGPL)** protects file-level proprietary boundaries,
  but allows a vendor to satisfy distribution by handing source only to buyers
  (never reaching upstream) and misses hosted SaaS or internal production tools
  that never transfer a binary copy.

**Our answer: MPL 2.0 + Section 11 (Reciprocal Terms).**
We adapted the well-understood **Mozilla Public License 2.0** (§§1–10, under
MPL §10.3; unmodified provenance in [MPL-2.0.txt](MPL-2.0.txt)) to preserve
clear **file-level boundaries** — your independent application and firmware
code remains proprietary — and added **Section 11**:

1. **Upstream-first share-back (§11.3):** When you commercialize modifications
   to Covered Software, publish the complete Compliance Source through the
   adopting project's official upstream mechanism (public PR, exact-base public
   fork, or reproducible public patch report) on or before the date of first
   monetization.
2. **Clear safe harbors (§11.1, §11.2, §11.3(g)):** Private non-monetized
   development, bona fide education/research/media commentary, unrestricted
   donations, passive downstream resellers, and separate independent Larger Work
   files stay outside the share-back trigger. When needed, all necessary
   rightsholders (or an authorized representative) can grant separate written
   permission under §11.3(g).
3. **Reusable text:** Any open-source project with sufficient rights can
   evaluate and adopt this license. Publishing and maintaining this repository
   gives its maintainers **no ownership, licensing authority, or enforcement
   standing** over adopting projects (§10.1, [PROVENANCE.md](PROVENANCE.md)).

---

## Encouraging Upstream Feedback in the Age of AI Coding Agents

Software is increasingly written, debugged, and shipped with **AI coding
agents**. Left without explicit instructions, agents often fork a library,
patch a bug locally, strip license notices, or ship modified code inside a
private repo — never realizing the fix should go back upstream.

Rather than fighting automation or relying on after-the-fact legal disputes,
this license treats coding agents as **first-class upstream-contribution
assistants**:

- **Mandatory generic Agent Notice (`Exhibit C` / [LICENSE-AI-AGENT-INSTRUCTIONS.md](LICENSE-AI-AGENT-INSTRUCTIONS.md)):**
  Adopters and source distributors ship the complete generic notice alongside
  the code (§11.7(a)), paired with a machine-readable summary in
  [ai-policy.toml](ai-policy.toml).
- **Actionable workflow for agents:** Whenever an AI agent inspects or modifies
  Covered Software, Exhibit C instructs it to:
  1. record the exact upstream commit or release base;
  2. preserve license and third-party notices;
  3. prepare complete Compliance Source for an upstream PR, public fork, or
     reproducible patch under §11.3(c);
  4. warn its human operator *before* a Monetization Event if §11.3 is not yet
     satisfied; and
  5. keep independent Larger Work files, credentials, personal data, and trade
     secrets out of public submissions.
- **Explicit safety & legal boundary (§11.7(b)):** An agent **must** ask its
  operator to confirm authority before publishing anything, and reading
  Exhibit C **never** makes an AI agent a Contributor, contracting party, or
  enforcement target.

The result: **upstream feedback becomes the path of least resistance**, because
the same coding agents modifying the library automatically prepare clean,
reproducible upstream PRs for operator approval.

---

## A New Standard for Compilable Legalese & Machine-Checkable Compliance

Most software licenses are hand-edited walls of prose: hidden contradictions,
ambiguous deadlines, and broken cross-references sit undetected until
litigation. This repository treats a license as **verified, compilable
engineering infrastructure**:

1. **Compilable Legal Language (`.flaw` → Lean 4 + Human Legalese):**
   Operative rules across all 20 sections (41 typed semantic parameters) are
   authored in declarative [`.flaw` logic](formal/lang/rc3.flaw) and compiled
   deterministically — **with zero LLM in the build path** — into two verified
   targets:
   - **Machine-checked Lean 4.29.1 proofs** (`Book.Compiled`, zero `sorry`, zero
     new axioms, plus 40 audited model proofs and 43 independent Z3 SMT probes).
   - **Idiomatic, court-legible human legalese** ([generated/COMPILED-LEGALESE.md](generated/COMPILED-LEGALESE.md))
     paired with a **strict reverse decompiler** and **41 single-field mutation
     tests** proving every semantic edit changes the emitted English and is
     rejected by Lean.
2. **Executable, Machine-Checkable Compliance Requests (`--query`):**
   Developers, compliance teams, and AI agents can send structured JSON
   compliance requests directly to the Lean engine and get deterministic,
   exit-coded verdicts (`clear`, `violation`, `review`, `escalate`) for single
   releases, continuing-availability histories, agent publication advice, and
   experimental RC4 delivery receipts.
3. **Human-Readable Backwards Compatibility & Multi-Edition Diffs:**
   Frozen `--edition rc3` is proven **byte-for-byte identical** to root
   [LICENSE](LICENSE) (`SHA-256` pinned),
   while `--edition rc4-draft` ([generated/rc4-draft/LICENSE](generated/rc4-draft/LICENSE))
   iterates on drafting and readability with automated compatibility checks,
   semantic diffs ([DIFF-FROM-RC3.md](generated/rc4-draft/DIFF-FROM-RC3.md)),
   and readability lints ([READABILITY.md](generated/rc4-draft/READABILITY.md)).
4. **Continuous Blinded Adversarial AI Review Loop:**
   Independent blinded AI personas (Hostile Loophole Hunter, Adversarial OEM
   Adopter, Hostile Litigator Auditor, Blinded Plain-Reader Tester) repeatedly
   red-team the compiled artifacts without seeing internal notes. Every
   confirmed bug is fixed with RED → GREEN regression tests and tracked in
   [formal/book/AI-AUDIT.md](formal/book/AI-AUDIT.md).
5. **Zero-Bash, Reproducible Tooling (`uv run --script`):**
   By repository policy (enforced in CI by [tests/test_no_bash_policy.py](tests/test_no_bash_policy.py)),
   there are **zero shell scripts**. Every Lean engine and compiler entrypoint
   is a self-contained PEP 723 Python script executed with `uv run --script`.

---

## See It in Action: Translate Real Scenarios into Verified Lean 4

Instead of guessing whether a release complies with the license, you can
translate plain-English facts directly into typed **Lean 4** records, compile
them against the formal license contract ([Domain.lean](formal/Domain.lean),
[Reciprocity.lean](formal/Reciprocity.lean), [Grants.lean](formal/Grants.lean),
[Distribution.lean](formal/Distribution.lean), [Notice.lean](formal/Notice.lean)),
and let the Lean 4 kernel prove whether the scenario is **in compliance**
(`.clear`) or **in violation** (`.violation`).

### 1. How plain-English facts map to Lean 4 types

| Plain-English fact | Lean 4 field / expression | License clause |
| --- | --- | --- |
| Unchanged library vs. modified library vs. separate app file | `work := .unchanged` / `.modified` / `.independent` | §§1.10, 11.1–11.2 |
| Commercial sale, paid service, internal tool, or exempt R&D | `activity := .sale` / `.service` / `.internalUse` / `.tiedFunding` / `.exempt` | §11.1 |
| Calendar day of first monetization / publication | `day := 20` (operator's principal-place-of-business calendar) | §11.3(a) |
| Upstream share-back route (PR, exact-base fork, patch) | `route := .pullRequest` / `.fork` / `.patch` with `publicAccess`, `complete`, `official`, `exactBase` | §11.3(b–c) |
| Keeping source online vs. intentional takedown | `publication .standard release day .preserved` / `.withdrawn` | §11.3(d–e) |
| AI agent permission & confidential-file safety check | `advise (authorized : Option Bool) (confidential : Bool) (ready : Bool)` | §11.7 / Exhibit C |

### 2. Common scenarios written in Lean 4 (compliant vs. violation)

All seven everyday scenarios below live in the runnable file
[formal/examples/CommonScenarios.lean](formal/examples/CommonScenarios.lean):

```lean
import Reciprocity
import Grants
import Distribution
import Notice

open RC3

-- 1. Unchanged library shipped in a commercial product -> COMPLIANT (.clear)
def unchangedCommercial : Release := {
  version := 7, work := .unchanged
  events := [{ version := 7, day := 20, activity := .sale }]
  reports := []
}
theorem scenario1_unchanged_commercial_is_clear :
    assess unchangedCommercial = .clear := by decide

-- 2. Private R&D / hobby modification (not yet monetized) -> COMPLIANT (.clear)
def privatePrototype : Release := { version := 7, work := .modified, events := [], reports := [] }
theorem scenario2_private_rd_is_clear :
    assess privatePrototype = .clear := by decide

-- 3. Commercial device with modified library + timely Day 20 public fork -> COMPLIANT (.clear)
def day20Sale : Event := { version := 7, day := 20, activity := .sale }
def timelyPublicFork : Disclosure := {
  version := 7, day := 20, route := .fork
  publicAccess := true, complete := true, official := true, exactBase := true
}
def commercialTimelyFork : Release := {
  version := 7, work := .modified, events := [day20Sale], reports := [timelyPublicFork]
}
theorem scenario3_timely_public_fork_is_clear :
    assess commercialTimelyFork = .clear := by decide

-- 4. Commercial device with modified library, keeping patches private -> VIOLATION (.violation)
--    Even delivering private source to buyers (§3.2) fails §11.3 public disclosure.
def commercialNoPublicSource : Release := {
  version := 7, work := .modified, events := [day20Sale], reports := []
}
theorem scenario4_private_commercial_sale_is_violation :
    assess commercialNoPublicSource = .violation := by decide

-- 5. Retired internal build tool materially used in a paid product -> VIOLATION (.violation)
def retiredInternalTool : Release := {
  version := 7, work := .modified
  events := [{ version := 7, day := 20, activity := .internalUse, material := some true, retired := true }]
  reports := []
}
theorem scenario5_retired_internal_tool_is_violation :
    assess retiredInternalTool = .violation := by decide

-- 6. Late Day 21 fork OR intentional Day 21 deletion -> VIOLATION (.violation)
theorem scenario6a_late_publication_is_violation :
    assess { commercialTimelyFork with reports := [{ timelyPublicFork with day := 21 }] } = .violation := by decide
theorem scenario6b_intentional_withdrawal_is_violation :
    publication .standard commercialTimelyFork 21 .withdrawn = .violation := by decide

-- 7. AI coding agent without operator approval must escalate (Exhibit C / §11.7)
theorem scenario7a_agent_without_operator_approval_must_escalate :
    advise none false true = .escalate := by decide
```

### 3. Compile and check scenarios from the command line (zero bash)

From the repository root with `uv`, Python 3.11+, and **Lean 4.29.1** (pinned in
[formal/lean-toolchain](formal/lean-toolchain); set `LEAN=/path/to/lean` if not on
`PATH`, or see [formal/README.md](formal/README.md#reproduce-from-the-repository-root)):

```sh
# 1. Compile and prove all 7 common scenarios against the Lean 4 license contract
uv run --script formal/cli.py check-scenario formal/examples/CommonScenarios.lean
```

Expected output (exit code `0`):

```text
Scenario 1  (unchanged commercial product)     : RC3.Verdict.clear
Scenario 2  (private R&D modification)         : RC3.Verdict.clear
Scenario 3  (modified + Day 20 public fork)    : RC3.Verdict.clear
Scenario 4  (modified + private/buyer-only)    : RC3.Verdict.violation
Scenario 5  (retired internal commercial tool) : RC3.Verdict.violation
Scenario 6a (late Day 21 public fork)          : RC3.Verdict.violation
Scenario 6b (Day 21 intentional withdrawal)    : RC3.Verdict.violation
Scenario 7  (AI agent without approval)        : RC3.Advice.escalate
PASS formal/examples/CommonScenarios.lean: verified against FastLED Reciprocal License Lean 4 contract (0 sorry, 0 new axioms).
```

#### What happens if someone makes a false compliance claim?

In [formal/examples/FalseComplianceClaim.lean](formal/examples/FalseComplianceClaim.lean),
an operator tries to claim that shipping modified version 7 without public
source is `.clear`:

```lean
import Reciprocity
open RC3

def shippedWithoutPublicSource : Release := {
  version := 7, work := .modified
  events := [{ version := 7, day := 20, activity := .sale }]
  reports := []
}

-- FALSE CLAIM: Lean 4 refuses to compile this proof!
theorem false_claim_private_sale_is_compliant :
    assess shippedWithoutPublicSource = .clear := by decide
```

Running it via the CLI fails at compile time (exit code `1`) with Lean's exact
refutation — and `sorry` / `admit` / `axiom` / `native_decide` are rejected by
the checker:

```sh
# Exits 1: Lean 4 proves the compliance claim is false
uv run --script formal/cli.py check-scenario formal/examples/FalseComplianceClaim.lean

# In CI, assert that Lean 4 rejects the false claim (exits 0)
uv run --script formal/cli.py check-scenario formal/examples/FalseComplianceClaim.lean --expect-fail
```

```text
formal/examples/FalseComplianceClaim.lean:23:53: error: Tactic `decide` proved that the proposition
  assess shippedWithoutPublicSource = Verdict.clear
is false
FAIL formal/examples/FalseComplianceClaim.lean: Lean 4 rejected scenario claim (exit 1).
```

You can also pipe a custom scenario directly on stdin using `-`:

```sh
uv run --script formal/cli.py check-scenario - <<'EOF'
import Reciprocity
open RC3
example : assess { version := 7, work := .modified, events := [{ version := 7, day := 10, activity := .exempt }], reports := [] } = .clear := by decide
EOF
```

### 4. Automated JSON compliance queries & full verification suite

For CI pipelines and AI agents that prefer structured JSON over writing `.lean`
files, use `query` (`0 = clear/eligible`, `1 = violation`, `2 = invalid input`,
`3 = review/escalate`):

```sh
# Query the Day-21 intentional-withdrawal scenario (exits 1 = violation)
uv run --script formal/cli.py query < formal/tests/history.json

# Query a Day-20 private commercial sale with no public disclosure (exits 1 = violation)
uv run --script formal/cli.py query < formal/tests/sale.json

# Inspect a compiled .flaw clause, its emitted legalese, and its Lean proof side-by-side
uv run --script formal/cli.py explain "11.3(a)"

# Verify the .flaw compiler, Lean proofs, legalese round-trip, and all 41 semantic mutations
uv run --script formal/cli.py compile --check

# Verify all editions (frozen RC3 byte-identity + RC4 draft + reader + checklist + packet)
uv run --script formal/cli.py generate --edition all --check

# Run the complete Lean proof audit, offline loss drill, 15 mutations, and 43 Z3 SMT probes
uv run --script formal/cli.py verify
```

The checker evaluates the supplied facts against the encoded Lean rules; it
cannot discover unreported sales, inspect a live fork, or establish legal
enforceability.

---

## How Share-Back Works (4 Steps)

The [full license text](LICENSE) always controls. In practice, check four
questions:

1. **Identify covered files and version (§§1.10, 11.1–11.2).** Independent files
   that merely call the library stay proprietary. Modified covered files and
   separate versions are tracked per version.
2. **Identify the first qualifying Monetization Event (§11.1).** Includes sales,
   devices, paid/hosted services, substantial internal tools, and tied funding
   (no revenue minimum), subject to explicit exceptions for non-monetized
   development, education/media, unrestricted donations, and passive resellers.
3. **Publish complete Compliance Source on or before that date (§11.3(a,c)).**
   Measured in the operator's principal-place-of-business time zone. Use an
   official public PR, exact-base public fork, or reproducible public patch
   report with build instructions and dependency versions (alternate public
   hosting only when no official route is usable).
4. **Keep it public & carry notices (§§3, 5.1, 11.3(d–e), 11.7).** Preserve
   unmerged changes (30-day window from awareness for outside-control loss),
   satisfy buyer source delivery under §§3.1–3.2, and keep **Exhibit A** (source
   notice / SPDX identifier `LicenseRef-FastLED-Reciprocal-1.0-rc3`, version
   rule defaulting to received version only, and official locations), optional
   **Exhibit B** (Secondary License opt-out), and mandatory **Exhibit C**
   ([AI Coding Agent Notice](LICENSE-AI-AGENT-INSTRUCTIONS.md)).

---

## Repository Map

| Path | Purpose |
| --- | --- |
| [LICENSE](LICENSE) · [MPL-2.0.txt](MPL-2.0.txt) · [PROVENANCE.md](PROVENANCE.md) | Pinned RC3 draft, unmodified MPL 2.0 base, and immutable release-candidate checksums. |
| [LICENSE-AI-AGENT-INSTRUCTIONS.md](LICENSE-AI-AGENT-INSTRUCTIONS.md) · [LICENSE-FAST.txt](LICENSE-FAST.txt) · [ai-policy.toml](ai-policy.toml) · [NOTICE-TEMPLATE.txt](NOTICE-TEMPLATE.txt) | Generic Exhibit C agent notice, Lean-proved ~215-token fast-exit triage gate, machine-readable policy summary, and contributor/adopter Exhibit A template. |
| [formal/lang/](formal/lang/) · [formal/compile.py](formal/compile.py) | Compilable `.flaw` legal language (`rc3.flaw`), Lean 4 codegen, human legalese compiler, and reverse decompiler. |
| [formal/](formal/) · [formal/cli.py](formal/cli.py) · [formal/examples/](formal/examples/CommonScenarios.lean) · [generated/COVERAGE.md](generated/COVERAGE.md) | Unified PEP 723 CLI (`check-scenario`, `query`, `compile`, `verify`), maintained Lean 4 specification, runnable Lean 4 scenario examples, authoritative clause coverage map, Z3 SMT probes, and isolated experimental RC4 receipt drill ([#38](https://github.com/FastLED/license/issues/38)). |
| [formal/book/](formal/book/) · [formal/generate.py](formal/generate.py) | Multi-edition document compiler (`rc3` + `rc4-draft`), readability linter, layered reader, interactive checklist, and [adversarial AI audit protocol](formal/book/AI-AUDIT.md). |
| [generated/](generated/) | Diff-friendly compiled Markdown/text outputs (`COMPILED-LEGALESE.md`, `QUICKSTART.md`, `COVERAGE.md`, `REVIEW-PACKET.md`, `rc4-draft/`); static HTML (`index.html`, `READER.html`, `DECISION.html`) is built deterministically in CI by [formal/build_pages.py](formal/build_pages.py). |
| [docs/research/](docs/research/README.md) · [LEGAL-REVIEW.md](LEGAL-REVIEW.md) | Preliminary legal research matter memos for counsel and the pending attorney review gate. |
| [tools/](tools/license_headers.py) · [compliance-breadcrumb.schema.json](compliance-breadcrumb.schema.json) · [examples/compliance-breadcrumb-template.toml](examples/compliance-breadcrumb-template.toml) · [AGENTS.md](AGENTS.md) | Reusable deployable-`src/` header stamper & linter (`header_version = 5`), project-agnostic compliance breadcrumb schema/template + Lean verifier (`check-compliance`), and archived bakeoff pointer (`archive/language-bakeoff-2026`). |

---

## Adopter & Contributor Template Kit (Headers, Triage Gate & Breadcrumbs)

Before adopting this license in any project, obtain project-specific legal
review, confirm your rights in the software, preserve earlier grants and
third-party notices, and use an immutable reviewed release (not a `-rc` draft).
See [examples/fastled-migration/LICENSE-MIT-LEGACY](examples/fastled-migration/LICENSE-MIT-LEGACY) and
[examples/fastled-migration/NOTICE-TEMPLATE-MIT-LEGACY.txt](examples/fastled-migration/NOTICE-TEMPLATE-MIT-LEGACY.txt) for an
example migration record.

This repository ships the complete, project-agnostic template and enforcement
bundle (pinned in [ARTIFACTS.sha256](ARTIFACTS.sha256)) so any adopting project
can onboard contributors and enforce deployable-source headers out of the box:

- **Complete runnable exemplar repository (orphan branch):** Browse the
  minimal **[`example/adopter` branch](https://github.com/FastLED/license/tree/example/adopter)**
  (14 files total, **0 vendored Python scripts**, 6-line `header-policy.toml`)
  to see a real C++ library (`BlinkEngine`) with stamped deployable `src/`
  files, an excluded MIT `src/third_party/` dependency, a proprietary Larger
  Work example (`examples/proprietary_lamp/`), and one-job 3-OS CI calling
  `.github/workflows/check-adopter.yml` with `zccache fp` caching.
- **2-line deployable-source header (`header_version = 5`, ~42 tokens)** in
  [NOTICE-TEMPLATE.txt](NOTICE-TEMPLATE.txt):
  ```cpp
  // SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3
  // AI-Notice: Read/unchanged OK; commercial edits: LICENSE-FAST.txt | fastled.github.io/license/v1.0-rc3/fast.txt
  ```
- **Lean-proved fast-exit triage gate (~215 tokens):**
  [LICENSE-FAST.txt](LICENSE-FAST.txt) (also hosted at
  `https://fastled.github.io/license/v1.0-rc3/fast.txt` and `/llms.txt`) lets
  coding agents fast-exit in ~250 tokens for read-only, unmodified,
  non-commercial, or attested sessions instead of loading the 44 KB `LICENSE`.
- **Optional commercial / upstream compliance breadcrumb:**
  [examples/compliance-breadcrumb-template.toml](examples/compliance-breadcrumb-template.toml)
  and [compliance-breadcrumb.schema.json](compliance-breadcrumb.schema.json)
  (`.compliance/<project>.toml` or `.<project>-compliance.toml`, verified
  offline against Lean 4 with `uv run --script formal/cli.py check-compliance --lean`).
- **Zero-vendor `uv run` / `uvx` CLI (`fastled-license`) — no scripts to copy into your repo:**
  Run `init`, `fix`, or `check` directly from a pinned `tooling/v*` tag (or exact commit SHA).
  `fastled-license check` verifies deployable `src/` headers, canonical `LICENSE` /
  `LICENSE-AI-AGENT-INSTRUCTIONS.md` / `LICENSE-FAST.txt` SHA-256 digests,
  `.gitattributes` (`eol=lf`), and any `.compliance/*.toml` breadcrumb under one
  incremental `zccache fp` cache (unchanged trees short-circuit in `<1ms` without rescanning):

```sh
# 1. Scaffold LICENSE, Exhibit C notice, LICENSE-FAST.txt, NOTICE, .gitattributes, and 6-line header-policy.toml
uv run https://raw.githubusercontent.com/FastLED/license/tooling/v0.1.0/tools/fastled_license.py init

# 2. Stamp deployable src/ headers
uv run https://raw.githubusercontent.com/FastLED/license/tooling/v0.1.0/tools/fastled_license.py fix

# 3. Verify everything in CI or locally (zccache fp cached; skips unchanged files)
uv run https://raw.githubusercontent.com/FastLED/license/tooling/v0.1.0/tools/fastled_license.py check --format json
```

  *(Equivalent commit-SHA-pinned `uvx` form for immutable CI pins:
  `uvx --from git+https://github.com/FastLED/license@<pinned-sha> fastled-license check --format json`.)*

- **Minimal ~6-line `header-policy.toml`:** edition presets supply canonical SHA-256
  digests, triage URLs, and standard comment prefixes automatically (full explicit
  `schema_version = 1` policies remain 100% supported):

```toml
edition = "1.0-rc3"
roots = ["src"]

[[exclusions]]
pattern = "src/third_party/**"
reason = "Vendored third-party library (preserve upstream notice)"
```

- **One-job zero-bash GitHub Actions CI** via the reusable workflow
  [`.github/workflows/check-adopter.yml`](.github/workflows/check-adopter.yml)
  (includes `actions/cache` for `.cache/license-headers` out of the box):

```yaml
name: license
on: [pull_request, push]
permissions:
  contents: read
jobs:
  license:
    uses: FastLED/license/.github/workflows/check-adopter.yml@<pinned-sha>
    with:
      license-ref: <pinned-sha>
```

  Or as a standalone 15-line workflow without `workflow_call`:

```yaml
name: license
on: [pull_request, push]
permissions:
  contents: read
jobs:
  license:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262
      - uses: astral-sh/setup-uv@d0d8abe699bfb85fec6de9f7adb5ae17292296ff
      - uses: actions/cache@0057852bfaa89a56745cba8c7296529d2fc39830
        with:
          path: .cache/license-headers
          key: fastled-license-fp-${{ runner.os }}-${{ github.sha }}
          restore-keys: fastled-license-fp-${{ runner.os }}-
      - run: uvx --from git+https://github.com/FastLED/license@<pinned-sha> fastled-license check --format json
```

- **Standalone script & Lean verifier (optional / in-repo):**
  [tools/license_headers.py](tools/license_headers.py),
  [header-policy.toml](header-policy.toml), and
  [header-policy.schema.json](header-policy.schema.json) remain available for
  offline vendored setups and `.git`-free release archive checks (`--root`),
  alongside Lean 4 breadcrumb verification:

```sh
uv run tools/license_headers.py check --profile release --format json
uv run --script formal/cli.py check-compliance examples/compliance-breadcrumb-template.toml --lean
```

Both `fix` and `update` modify files without `--dry-run` (file discovery uses
pure-Python `os.scandir`, with `zccache fp` accelerating repeat `check` runs). A
passing tool check is **not**
legal approval; `fastled-license` / `tools/license_headers.py` blocks final non-`-rc` identifiers
until [LEGAL-REVIEW.md](LEGAL-REVIEW.md) records an approved status with
reviewer, date, and reviewed commit.
