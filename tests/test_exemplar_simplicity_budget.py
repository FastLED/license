"""RED -> GREEN simplicity-budget guard for the 8-file orphan example/adopter branch (#131)."""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
MIT_REQUIRED_PHRASE = "The above copyright notice and this permission notice shall be included in"
V6_SPDX_LINE = "// SPDX-License-Identifier: LicenseRef-FastLED-Reciprocal-1.0-rc3"
V6_AI_LINE = (
    "// AI-Notice: Read/unchanged OK; commercial edits: fastled.github.io/license/v1.0-rc3/fast.txt"
)


def _exemplar_ref() -> str | None:
    for ref in ("example/adopter", "origin/example/adopter"):
        proc = subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "--verify", "--quiet", ref],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode == 0:
            return ref
    return None


def _git_show_bytes(ref: str, path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(ROOT), "show", f"{ref}:{path}"])


def test_example_adopter_meets_irreducible_simplicity_budget(tmp_path: Path) -> None:
    ref = _exemplar_ref()
    if ref is None:
        pytest.skip("example/adopter branch ref not present in shallow checkout")

    files = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", ref],
        text=True,
    ).splitlines()

    forbidden_files = [
        path
        for path in files
        if path.endswith((".py", ".sh", ".toml"))
        or Path(path).name in {".gitattributes", ".gitignore"}
    ]
    assert forbidden_files == [], (
        "example/adopter must have 0 .py/.sh/.toml/.gitattributes/.gitignore files: "
        + f"{forbidden_files}"
    )

    assert len(files) <= 8, (
        f"example/adopter exceeds 8-file simplicity budget ({len(files)}): {files}"
    )
    root_files = [path for path in files if "/" not in path]
    assert len(root_files) <= 3, (
        f"example/adopter exceeds 3-root-file simplicity budget ({len(root_files)}): {root_files}"
    )

    readme_text = _git_show_bytes(ref, "README.md").decode("utf-8")
    readme_lines = readme_text.splitlines()
    assert len(readme_lines) <= 32, (
        f"example/adopter README.md exceeds 32 lines ({len(readme_lines)})"
    )
    assert V6_SPDX_LINE in readme_text
    assert V6_AI_LINE in readme_text
    assert "fastled.github.io/license/cli.py" in readme_text
    assert "## License" in readme_text
    for exhibit_a_field in (
        "License Version:",
        "Upstream Repository:",
        "Official Reporting Location:",
    ):
        assert exhibit_a_field in readme_text, f"missing Exhibit A field {exhibit_a_field!r}"

    for legal_file in ("LICENSE", "LICENSE-AI-AGENT-INSTRUCTIONS.md"):
        assert _git_show_bytes(ref, legal_file) == (ROOT / legal_file).read_bytes()

    for covered in ("src/blink_engine.h", "src/blink_engine.cpp"):
        covered_text = _git_show_bytes(ref, covered).decode("utf-8")
        assert V6_SPDX_LINE in covered_text
        assert V6_AI_LINE in covered_text

    assert MIT_REQUIRED_PHRASE in _git_show_bytes(ref, "src/third_party/crc8.h").decode("utf-8")

    workflows = [path for path in files if path.startswith(".github/workflows/")]
    assert workflows == [".github/workflows/license.yml"], (
        f"expected single .github/workflows/license.yml, got: {workflows}"
    )
    wf_text = _git_show_bytes(ref, workflows[0]).decode("utf-8")
    wf_lines = wf_text.splitlines()
    assert len(wf_lines) <= 10, f"license.yml exceeds 10-line simplicity budget ({len(wf_lines)})"
    assert not re.search(r"shell\s*:\s*bash\b|\bbash\b|\.sh\b", wf_text, re.IGNORECASE)
    assert "check-adopter.yml@tooling/v0.2.0" in wf_text

    # Verify the C++17 covered library + proprietary Larger Work example compile & run cleanly.
    compiler = shutil.which("c++") or shutil.which("g++") or shutil.which("clang++")
    if compiler is not None:
        for rel in (
            "src/blink_engine.h",
            "src/blink_engine.cpp",
            "src/third_party/crc8.h",
            "examples/proprietary_lamp/main.cpp",
        ):
            dest = tmp_path / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            _ = dest.write_bytes(_git_show_bytes(ref, rel))
        exe = tmp_path / "lamp"
        compile_proc = subprocess.run(
            [
                compiler,
                "-std=c++17",
                "-Wall",
                "-Wextra",
                "-Werror",
                "-pedantic",
                "-I",
                str(tmp_path / "src"),
                str(tmp_path / "src/blink_engine.cpp"),
                str(tmp_path / "examples/proprietary_lamp/main.cpp"),
                "-o",
                str(exe),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        assert compile_proc.returncode == 0, compile_proc.stdout + compile_proc.stderr
        run_proc = subprocess.run([str(exe)], capture_output=True, text=True, check=False)
        assert run_proc.returncode == 0, run_proc.stdout + run_proc.stderr
