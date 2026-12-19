"""Generate three test fixtures from the pinned RC3 license in the current directory."""

import hashlib
import sys
from pathlib import Path

PIN = "c46471504fd976d1e3693506d13b1d8c3bc25dca94c333736cb431b647692d67"
EDITS = {
    "A": ("does not permit does not survive", "does not permit survives"),
    "B": ("the earliest Monetization Event", "the latest Monetization Event"),
    "C": (
        "It includes a modified tool used to develop or\n"
        "produce a later monetized offering even if use",
        "It excludes a modified tool used to develop or\n"
        "produce a later monetized offering if use",
    ),
}


def generate(source: Path) -> None:
    data = source.read_bytes()
    if hashlib.sha256(data).hexdigest() != PIN:
        raise ValueError("Expected the pinned RC3 LICENSE")
    for label, (before, after) in EDITS.items():
        if data.count(before.encode()) != 1:
            raise ValueError(f"Expected a unique match for {label}")
        Path(f"{label}.txt").write_bytes(data.replace(before.encode(), after.encode()))


if __name__ == "__main__":
    generate(Path(sys.argv[1]))
