// Non-deployable unit test — outside header-policy.toml profiles.release (roots = ["src"]).

#include <assert.h>

#include "blink_engine.h"

int main() {
  blink_engine::Rgb out = blink_engine::scale_brightness({200, 100, 50}, 128);
  assert(out.r == 100);
  assert(out.g == 50);
  assert(out.b == 25);
  return 0;
}
