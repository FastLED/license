// SPDX-License-Identifier: MIT
// Copyright (c) 2024 Example CRC Authors
// Vendored third-party component — explicitly excluded in header-policy.toml.

#pragma once

#include <stdint.h>

static inline uint8_t third_party_crc8_step(uint8_t crc, uint8_t byte) {
  crc ^= byte;
  for (int i = 0; i < 8; ++i) {
    crc = (crc & 0x80) ? static_cast<uint8_t>((crc << 1) ^ 0x07) : static_cast<uint8_t>(crc << 1);
  }
  return crc;
}
