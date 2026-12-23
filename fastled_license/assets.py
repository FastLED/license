"""Bundled legal assets and canonical edition presets for fastled-license."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum
from importlib import resources
from pathlib import Path
from types import MappingProxyType
from typing import Final

REPO_ROOT: Final[Path] = Path(__file__).resolve().parent.parent


class AssetName(StrEnum):
    """Canonical files bundled into the fastled-license wheel."""

    LICENSE = "LICENSE"
    AI_INSTRUCTIONS = "LICENSE-AI-AGENT-INSTRUCTIONS.md"
    FAST_TRIAGE = "LICENSE-FAST.txt"
    NOTICE_TEMPLATE = "NOTICE-TEMPLATE.txt"
    HEADER_POLICY_SCHEMA = "header-policy.schema.json"
    BREADCRUMB_SCHEMA = "compliance-breadcrumb.schema.json"


class EditionName(StrEnum):
    """Supported FastLED Reciprocal License editions."""

    RC3 = "1.0-rc3"


@dataclass(frozen=True)
class EditionPreset:
    """Canonical metadata and pinned SHA-256 digests for one license edition."""

    edition: EditionName
    license_id: str
    header_version: int
    license_sha256: str
    ai_document: str
    ai_document_sha256: str
    fast_triage_document: str
    fast_triage_sha256: str
    fast_triage_url: str
    old_license_ids: frozenset[str]


DEFAULT_EDITION: Final[EditionName] = EditionName.RC3
DEFAULT_ROOTS: Final[tuple[str, ...]] = ("src",)
DEFAULT_EXTENSIONS: Final[frozenset[str]] = frozenset(
    {"h", "hpp", "cpp", "c", "cc", "cxx", "ino", "s", "S"}
)
DEFAULT_COMMENTS: Final[Mapping[str, str]] = MappingProxyType(
    {
        "h": "//",
        "hpp": "//",
        "cpp": "//",
        "c": "//",
        "cc": "//",
        "cxx": "//",
        "ino": "//",
        "s": "//",
        "S": "//",
        "js": "//",
        "ts": "//",
        "mts": "//",
        "rs": "//",
        "go": "//",
        "py": "#",
        "sh": "#",
        "cmake": "#",
        "toml": "#",
        "yaml": "#",
        "yml": "#",
    }
)

EDITIONS: Final[Mapping[EditionName, EditionPreset]] = MappingProxyType(
    {
        EditionName.RC3: EditionPreset(
            edition=EditionName.RC3,
            license_id="LicenseRef-FastLED-Reciprocal-1.0-rc3",
            header_version=6,
            license_sha256="c46471504fd976d1e3693506d13b1d8c3bc25dca94c333736cb431b647692d67",
            ai_document=AssetName.AI_INSTRUCTIONS.value,
            ai_document_sha256="51a0ef022d3ade2ff0b7412aff9db9d33adc954d9dbfb0402c11037ad6bf7603",
            fast_triage_document=AssetName.FAST_TRIAGE.value,
            fast_triage_sha256="41da2b677308aba4579176cf7c5a271f0d63f836d7a06522fb6f7d7a731a3dbb",
            fast_triage_url="fastled.github.io/license/v1.0-rc3/fast.txt",
            old_license_ids=frozenset(
                {
                    "LicenseRef-FastLED-Reciprocal-1.0",
                    "LicenseRef-FastLED-Reciprocal-1.0-rc1",
                    "LicenseRef-FastLED-Reciprocal-1.0-rc2",
                }
            ),
        ),
    }
)


def read_asset_bytes(asset: AssetName) -> bytes:
    """Read a bundled legal or schema asset from the installed wheel or repo checkout."""
    packaged = resources.files("fastled_license").joinpath("assets", asset.value)
    if packaged.is_file():
        return packaged.read_bytes()
    repo_candidate = REPO_ROOT / asset.value
    if repo_candidate.is_file():
        return repo_candidate.read_bytes()
    msg = f"bundled asset not found: {asset.value}"
    raise FileNotFoundError(msg)


def starter_header_policy_toml(preset: EditionPreset) -> str:
    """Render a minimal zero-ceremony header-policy.toml for an adopting project."""
    return (
        f'edition = "{preset.edition.value}"\n'
        'roots = ["src"]\n\n'
        "# [[exclusions]]\n"
        '# pattern = "src/third_party/**"\n'
        '# reason = "Vendored third-party library (preserve upstream notice)"\n'
    )
