#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["zstandard>=0.23.0"]
# ///
"""Pure-Python Lean 4.29.1 bootstrap and CI gate runner (zero bash)."""

from __future__ import annotations

import hashlib
import importlib
import io
import os
import platform
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.request
from pathlib import Path
from typing import BinaryIO, Protocol

ROOT = Path(__file__).resolve().parent.parent
LEAN_VERSION = "4.29.1"
LINUX_ARCHIVE_URL = (
    f"https://github.com/leanprover/lean4/releases/download/v{LEAN_VERSION}/"
    f"lean-{LEAN_VERSION}-linux.tar.zst"
)
LINUX_ARCHIVE_SHA256 = "bf062d29556d655685fb287563c249ad6a8fde34352c18b5e32568a595c1aec1"


class _ZstdDecompressor(Protocol):
    def stream_reader(self, source: BinaryIO) -> BinaryIO: ...


class _ZstdModule(Protocol):
    def ZstdDecompressor(self) -> _ZstdDecompressor: ...


def _has_pinned_lean(exe: str) -> bool:
    try:
        out = subprocess.check_output([exe, "--version"], text=True, timeout=15)
    except (OSError, subprocess.SubprocessError):
        return False
    return f"version {LEAN_VERSION}," in out


def _download_with_retries(url: str, dest: Path, attempts: int = 3) -> None:
    last_error: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(url, timeout=120) as resp:
                dest.write_bytes(resp.read())
            return
        except OSError as exc:
            last_error = exc
            if attempt < attempts:
                time.sleep(2 * attempt)
    raise RuntimeError(f"Failed to download {url} after {attempts} attempts: {last_error}")


def _extract_tar_zst(archive: Path, target_dir: Path) -> None:
    zstd_mod: _ZstdModule = importlib.import_module("zstandard")  # type: ignore[assignment]
    decompressor = zstd_mod.ZstdDecompressor()
    with archive.open("rb") as raw_fh, decompressor.stream_reader(raw_fh) as reader:
        tar_bytes = reader.read()
    with tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:") as tf:
        tf.extractall(path=target_dir, filter="data")


def ensure_lean(scratch: Path) -> str:
    """Return path to Lean 4.29.1, downloading and verifying it on Linux if absent."""
    for candidate in filter(None, [os.environ.get("LEAN"), shutil.which("lean")]):
        if _has_pinned_lean(candidate):
            return candidate

    if platform.system() != "Linux" or platform.machine() not in ("x86_64", "AMD64"):
        raise RuntimeError(
            f"Lean {LEAN_VERSION} not found on PATH or LEAN, and automatic bootstrap "
            f"only supports Linux x86_64 (detected {platform.system()} {platform.machine()})."
        )

    archive = scratch / f"lean-{LEAN_VERSION}-linux.tar.zst"
    _download_with_retries(LINUX_ARCHIVE_URL, archive)
    actual = hashlib.sha256(archive.read_bytes()).hexdigest()
    if actual != LINUX_ARCHIVE_SHA256:
        raise RuntimeError(
            f"SHA-256 mismatch for {archive.name}: expected {LINUX_ARCHIVE_SHA256}, got {actual}"
        )
    _extract_tar_zst(archive, scratch)
    lean_bin = scratch / f"lean-{LEAN_VERSION}-linux/bin/lean"
    if not _has_pinned_lean(str(lean_bin)):
        raise RuntimeError(f"Extracted Lean binary failed version check: {lean_bin}")
    return str(lean_bin)


def run_step(cmd: list[str], env: dict[str, str]) -> None:
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=ROOT, env=env, check=True)


def main() -> int:
    runner_temp = os.environ.get("RUNNER_TEMP")
    base_tmp = Path(runner_temp) if runner_temp else None
    with tempfile.TemporaryDirectory(dir=base_tmp) as tmp:
        lean_exe = ensure_lean(Path(tmp))
        env = {**os.environ, "LEAN": lean_exe}
        steps: list[list[str]] = [
            ["uv", "run", "pyrighter", "--baselinemode", "lock"],
            [
                "uv",
                "run",
                "pytest",
                "-q",
                "formal/book",
                "formal/lang",
                "tests/test_readme_scenarios.py",
                "tests/test_compliance_breadcrumb.py",
            ],
            [
                "uv",
                "run",
                "--script",
                "formal/cli.py",
                "check-compliance",
                "examples/compliance-breadcrumb-template.toml",
                "--lean",
            ],
            [
                "uv",
                "run",
                "--script",
                "formal/cli.py",
                "check-scenario",
                "formal/examples/CommonScenarios.lean",
            ],
            [
                "uv",
                "run",
                "--script",
                "formal/cli.py",
                "check-scenario",
                "formal/examples/FalseComplianceClaim.lean",
                "--expect-fail",
            ],
            ["uv", "run", "--script", "formal/cli.py", "compile", "--check"],
            [
                "uv",
                "run",
                "--script",
                "formal/cli.py",
                "compile",
                "formal/lang/rc4.flaw",
                "--check",
            ],
            ["uv", "run", "--script", "formal/cli.py", "generate", "--edition", "all", "--check"],
            ["uv", "run", "--script", "tools/validate_research.py"],
            ["uv", "run", "--script", "formal/build_pages.py", "--output", str(Path(tmp) / "site")],
        ]
        for step in steps:
            run_step(step, env)
    print("PASS Lean CI suite (zero bash)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
