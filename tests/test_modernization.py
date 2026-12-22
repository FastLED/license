"""RED -> GREEN repository modernization and hygiene tests (#83)."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_no_superseded_formal_spike_directory_or_refs() -> None:
    """#84: formal/spike/ 2-clause pilot must be retired cleanly."""
    spike_dir = ROOT / "formal/spike"
    assert not spike_dir.exists(), "Superseded formal/spike/ directory still exists"

    tracked = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-files", "formal/spike"],
        text=True,
    ).splitlines()
    assert tracked == [], f"Tracked formal/spike files remain: {tracked}"

    pattern = re.compile(r"\bformal/spike\b|\bspike/(?:Clause|Permission|Cases)")
    hits: list[str] = []
    for base in (ROOT / "formal", ROOT / "pyproject.toml", ROOT / "AGENTS.md", ROOT / "README.md"):
        targets = [base] if base.is_file() else [p for p in base.rglob("*") if p.is_file()]
        for p in targets:
            if p.suffix in (".olean", ".pyc") or "__pycache__" in p.parts:
                continue
            text = p.read_text(encoding="utf8", errors="ignore")
            for lineno, line in enumerate(text.splitlines(), 1):
                if pattern.search(line):
                    hits.append(f"{p.relative_to(ROOT)}:{lineno}: {line.strip()}")
    assert hits == [], "Stale formal/spike references found:\n" + "\n".join(hits)
