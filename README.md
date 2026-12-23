# BlinkEngine — FastLED Reciprocal License Example

Minimal 8-file C++ library showing how to adopt the [FastLED Reciprocal License](https://fastled.github.io/license/).

## What This License Means in 10 Seconds
- **Use unchanged (even commercially):** keep your own product files closed-source.
- **Edit privately (hobby / R&D / testing):** stay private while non-commercial.
- **Ship or monetize edits to `src/`:** share your `src/` changes upstream first; your app stays closed-source.

## Layout
- `src/blink_engine.{h,cpp}` — covered library (2-line header)
- `src/third_party/crc8.h` — vendored MIT file (auto-excluded; upstream notice kept intact)
- `examples/proprietary_lamp/main.cpp` — independent closed-source app (no header required)

## The 2-Line Header (in `src/`)
```cpp
// SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3
// AI-Notice: Read/unchanged OK; commercial edits: fastled.github.io/license/v1.0-rc3/fast.txt
```

## Adopt in 60 Seconds (zero config files, zero copied scripts)
```sh
uv run https://fastled.github.io/license/cli.py init   # adds LICENSE + AI notice
uv run https://fastled.github.io/license/cli.py fix    # stamps src/ headers
uv run https://fastled.github.io/license/cli.py check  # verifies headers + digests
```

## License
- **License Version:** FastLED Reciprocal License 1.0-rc3 only ([LICENSE](LICENSE), [AI notice](LICENSE-AI-AGENT-INSTRUCTIONS.md))
- **Upstream Repository:** https://github.com/FastLED/license/tree/example/adopter
- **Official Reporting Location:** https://github.com/FastLED/license/issues
