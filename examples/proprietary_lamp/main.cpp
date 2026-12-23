// Copyright (c) 2026 Acme Lighting Corp. — Proprietary Larger Work (LICENSE §11.2)
// Independent application code calling unmodified BlinkEngine APIs stays proprietary.

#include "blink_engine.h"

int main() {
  blink_engine::Rgb led{255, 128, 32};
  blink_engine::Rgb dimmed = blink_engine::scale_brightness(led, 192);
  return dimmed.r > 0 ? 0 : 1;
}
