"""FastLED Reciprocal License zero-vendor adopter CLI and compliance engine."""

from __future__ import annotations

from fastled_license.assets import (
    DEFAULT_EDITION,
    EDITIONS,
    AssetName,
    EditionName,
    EditionPreset,
    read_asset_bytes,
)

__version__ = "0.1.0"

__all__ = [
    "DEFAULT_EDITION",
    "EDITIONS",
    "AssetName",
    "EditionName",
    "EditionPreset",
    "__version__",
    "read_asset_bytes",
]
