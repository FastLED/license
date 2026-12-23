# BlinkEngine — FastLED Reciprocal License Adopter Exemplar

> **Minimal orphan exemplar (`example/adopter`) of [FastLED/license](https://github.com/FastLED/license)**
> demonstrating **FastLED Reciprocal License 1.0-rc3** (*draft — [attorney review pending](https://github.com/FastLED/license/blob/main/LEGAL-REVIEW.md)*).
> Zero vendored Python scripts, zero JSON Schemas, one 6-line config, one fast cached command.

## Layout (14 Files)

| Path | Role | Stamped? |
| --- | --- | --- |
| `LICENSE` · `LICENSE-AI-AGENT-INSTRUCTIONS.md` · `LICENSE-FAST.txt` · `NOTICE` | Verbatim legal bundle & Exhibit C / triage gate | Root legal files |
| `header-policy.toml` · `.gitattributes` | 6-line edition config + LF pin for Windows SHA-256 | Config |
| `.github/workflows/license.yml` | 3-OS CI calling reusable `check-adopter.yml` (`zccache fp` cached) | CI |
| `src/blink_engine.{h,cpp}` | Deployable library source (Covered Software) | **YES** (2-line header) |
| `src/third_party/crc8.h` | Excluded vendored MIT file (full MIT notice intact) | **NO** |
| `examples/proprietary_lamp/main.cpp` | Independent proprietary Larger Work (§11.2) | **NO** |
| `tests/test_blink_engine.cpp` | Non-deployable unit test | **NO** |

## 2-Line Header in `src/`

```cpp
// SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3
// AI-Notice: Read/unchanged OK; commercial edits: LICENSE-FAST.txt | fastled.github.io/license/v1.0-rc3/fast.txt
```

## Run Locally (One Command, Zero Vendored Tools)

```sh
# Check headers, legal SHA-256 digests, and .gitattributes (<1ms on warm zccache fp hit)
uvx --from git+https://github.com/FastLED/license@1108a360fff2eeb5510840a444a345c73c9d045b fastled-license check --format json

# Stamp missing or outdated deployable src/ headers
uvx --from git+https://github.com/FastLED/license@1108a360fff2eeb5510840a444a345c73c9d045b fastled-license fix
```

## Downstream Commercial Forks

Upstream libraries omit `.compliance/*.toml`. Downstream commercial modifiers can commit a
human-authored `.compliance/<project>.toml` (template:
[`examples/compliance-breadcrumb-template.toml`](https://github.com/FastLED/license/blob/main/examples/compliance-breadcrumb-template.toml));
`fastled-license check` validates it automatically when present.
