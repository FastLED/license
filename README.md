# BlinkEngine — FastLED Reciprocal License Adopter Exemplar

> **Orphan exemplar branch (`example/adopter`) of [FastLED/license](https://github.com/FastLED/license).**
> This branch demonstrates a minimal, self-contained C++ library repository adopting the
> **FastLED Reciprocal License 1.0-rc3** (draft — [attorney review pending](https://github.com/FastLED/license/blob/main/LEGAL-REVIEW.md)).
> Clone or copy this layout as a starting template for your own project (using an attorney-reviewed
> release tag once available, not a `-rc` draft, for production releases).

---

## Repository Layout

| Path | Role | Stamped with 2-line header? |
| --- | --- | --- |
| `LICENSE` | Verbatim pinned FastLED Reciprocal License text | Root license file |
| `LICENSE-AI-AGENT-INSTRUCTIONS.md` | Mandatory Exhibit C AI Coding Agent Notice (§11.7(a)) | Root required file |
| `LICENSE-FAST.txt` | Lean-proved ~216-token fast-exit triage gate for AI coding agents | Root companion file |
| `ai-policy.toml` | Machine-readable policy summary matching Exhibit C | Root companion file |
| `NOTICE` | Exhibit A / C project notice (Upstream Repository & Official Reporting Location) | Root project notice |
| `PROVENANCE.md` · `.gitattributes` | Pinned `FastLED/license` commit SHA, SHA-256 checksums, and `eol=lf` checkout rule for Windows SHA-256 stability | Audit provenance |
| `header-policy.toml` · `tools/license_headers.py` | Deployable-`src/` header policy (`header_version = 5`) and strictly typed zero-bash PEP 723 checker/stamper | Enforcement tooling |
| `pyproject.toml` · `tools/verify_exemplar.py` · `tests/test_exemplar.py` | Strict `basedpyright` (`typeCheckingMode = "all"`), strict `ruff`, JSON Schema validation, provenance digest verification, and C++17 build checks | Quality & compliance gates |
| `src/blink_engine.h` · `src/blink_engine.cpp` | **Deployable library source** (Covered Software) | **YES** (2-line `SPDX` + `AI-Notice`) |
| `src/third_party/crc8.h` | Vendored third-party MIT library | **NO** — explicitly excluded in `header-policy.toml` with provenance |
| `examples/proprietary_lamp/main.cpp` | Independent Larger Work application calling `blink_engine.h` (§11.2) | **NO** — stays proprietary; not Covered Software |
| `tests/test_blink_engine.cpp` | Non-deployable unit test | **NO** — outside `profiles.release` (`roots = ["src"]`) |
| `.compliance/blink-engine.toml` | Optional downstream compliance breadcrumb (§11.3(c) / §11.3(g)) | Machine-checked via `formal/cli.py check-compliance` |
| `.github/workflows/license-headers.yml` | 3-OS (Linux/macOS/Windows) zero-bash CI running `ruff`, `basedpyright` (`all`), `pytest`, header check, JSON Schema checks, and C++17 build | Automated CI gate |

---

## What the 2-Line Header Looks Like in `src/`

Every FastLED-Reciprocal-owned deployable source file under `src/` carries:

```cpp
// SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3
// AI-Notice: Read/unchanged OK; commercial edits: LICENSE-FAST.txt | fastled.github.io/license/v1.0-rc3/fast.txt

#pragma once
```

- **Read-only / unmodified API users** exit immediately from Line 2 (~42 tokens, 0 extra reads).
- **Private non-commercial R&D, hobbyists, or attested commercial adopters** fast-exit from `LICENSE-FAST.txt` (~216 tokens) without loading the 44 KB `LICENSE`.
- **Unattested commercial modifiers** halt and alert the human operator before shipping.

---

## Verify Locally (Zero Bash)

From the root of this branch with `uv`:

```sh
# 1. Strict Python linting, formatting, and basedpyright (typeCheckingMode = "all")
uv run ruff check .
uv run ruff format --check .
uv run basedpyright

# 2. Full exemplar test suite (positive + negative header checks, schemas, provenance, C++17)
uv run pytest -q

# 3. Verify all deployable src/ headers (fast incremental mode via zccache fp:
#    unchanged files are skipped in <1ms on repeat runs; pass --no-cache for a full rescan)
uv run tools/license_headers.py check --profile release --format json

# 4. Preview what an update run would change (dry-run; exits 0 when already compliant)
uv run tools/license_headers.py update --profile release --dry-run

# 5. Pure-Python cross-platform provenance, JSON Schema, repo-hygiene, and C++17 verification
uv run tools/verify_exemplar.py --cpp
```

To verify `.compliance/blink-engine.toml` directly against the Lean 4 license contract from a checkout of `FastLED/license`:

```sh
uv run --script /path/to/license/formal/cli.py check-compliance .compliance/blink-engine.toml --strict-git --lean
```

---

## How to Adapt This Exemplar for Your Project

1. Wait for an immutable, attorney-reviewed `FastLED/license` release tag (do not ship production software under a `-rc` draft without legal review).
2. Replace `NOTICE` placeholders (`Upstream Repository`, `Official Reporting Location`) with your project's URLs.
3. Audit your `src/` tree and list every third-party or separately licensed path under `[[exclusions]]` in `header-policy.toml` with a clear `reason` and `provenance`.
4. Run `uv run tools/license_headers.py update --profile release` to stamp your deployable `src/` files and enable `.github/workflows/license-headers.yml` in CI.
5. Delete `.compliance/blink-engine.toml` in your upstream library repo (`.compliance/<project>.toml` is for **downstream commercial/fork adopters**, included here so adopters can see a complete working example).
