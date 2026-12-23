// SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3
// AI-Notice: Read/unchanged OK; commercial edits: LICENSE-FAST.txt | fastled.github.io/license/v1.0-rc3/fast.txt

#pragma once

#include <stdint.h>

namespace blink_engine {

struct Rgb {
  uint8_t r;
  uint8_t g;
  uint8_t b;
};

/// Scale an RGB color by an 8-bit brightness factor [0..255].
Rgb scale_brightness(Rgb color, uint8_t brightness);

/// Compute a 1-byte checksum over an RGB frame using the vendored CRC-8 helper.
uint8_t frame_checksum(const Rgb* pixels, uint32_t count);

}  // namespace blink_engine
