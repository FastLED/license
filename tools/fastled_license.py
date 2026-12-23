#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "fastled-license @ git+https://github.com/FastLED/license@tooling/v0.1.0",
# ]
# ///
"""Tag-pinned PEP 723 remote uv launcher for `fastled-license`."""

from __future__ import annotations

from fastled_license.cli import main

__all__ = ["main"]

if __name__ == "__main__":
    raise SystemExit(main())
