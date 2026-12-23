// SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3
// AI-Notice: Read/unchanged OK; commercial edits: LICENSE-FAST.txt | fastled.github.io/license/v1.0-rc3/fast.txt

#include "blink_engine.h"

#include "third_party/crc8.h"

namespace blink_engine {

Rgb scale_brightness(Rgb color, uint8_t brightness) {
  return Rgb{
      static_cast<uint8_t>((static_cast<uint16_t>(color.r) * brightness) >> 8),
      static_cast<uint8_t>((static_cast<uint16_t>(color.g) * brightness) >> 8),
      static_cast<uint8_t>((static_cast<uint16_t>(color.b) * brightness) >> 8),
  };
}

uint8_t frame_checksum(const Rgb* pixels, uint32_t count) {
  uint8_t crc = 0;
  for (uint32_t i = 0; i < count; ++i) {
    crc = third_party_crc8_step(crc, pixels[i].r);
    crc = third_party_crc8_step(crc, pixels[i].g);
    crc = third_party_crc8_step(crc, pixels[i].b);
  }
  return crc;
}

}  // namespace blink_engine
