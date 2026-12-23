# BlinkEngine — FastLED Reciprocal License Exemplar

Minimal orphan exemplar (`example/adopter`) of [FastLED/license](https://github.com/FastLED/license)
using **1.0-rc3** (*draft — [attorney review pending](https://github.com/FastLED/license/blob/main/LEGAL-REVIEW.md)*).
14 files, 0 vendored `.py` files, 6-line `header-policy.toml`, one cached `uv run` command.

## Layout

- **Legal bundle:** `LICENSE`, `LICENSE-AI-AGENT-INSTRUCTIONS.md` (§11.7(a)), `LICENSE-FAST.txt`, `NOTICE`
- **Config & CI:** `header-policy.toml` (6 lines), `.gitattributes` (`eol=lf`), `.github/workflows/license.yml` (3-OS + C++17)
- **Stamped `src/` (2-line v5 header):** `src/blink_engine.h`, `src/blink_engine.cpp`
- **Unstamped / excluded:** `src/third_party/crc8.h` (MIT), `examples/proprietary_lamp/main.cpp` (§11.2 Larger Work), `tests/test_blink_engine.cpp`

## Run Locally (Zero Vendored Tools, `<1ms` Warm `zccache fp` Cache)

```sh
# Check headers, legal SHA-256 digests, and .gitattributes
uv run https://raw.githubusercontent.com/FastLED/license/tooling/v0.1.0/tools/fastled_license.py check --format json

# Stamp missing or outdated deployable src/ headers
uv run https://raw.githubusercontent.com/FastLED/license/tooling/v0.1.0/tools/fastled_license.py fix
```

## Downstream Commercial Forks

Upstream libraries omit `.compliance/*.toml`. Downstream commercial modifiers can commit a
human-authored `.compliance/<project>.toml`
([template](https://github.com/FastLED/license/blob/main/examples/compliance-breadcrumb-template.toml));
`fastled-license check` validates it automatically when present.
