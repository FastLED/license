from pathlib import Path

import pytest

from formal.spike.document import document, sync_document
from formal.spike.permission import Policy
from formal.spike.test_clause import BASE, TEXT
from formal.spike.test_permission import BODY


def test_sections() -> None:
    rendered = document(Policy(BASE, True))
    assert rendered.startswith("# Experimental")
    assert "non-operative" in rendered
    assert TEXT in rendered
    exception, instruction = BODY.removeprefix(TEXT + " ").split(" Assessment instruction. ")
    assert exception in rendered
    assert rendered.index("## Assessment instruction") < rendered.index(instruction)
    assert "authorized to grant" not in document(Policy(BASE, False))


def test_freshness(tmp_path: Path) -> None:
    path = tmp_path / "generated.md"
    policy = Policy(BASE, True)
    with pytest.raises(SystemExit, match="--write"):
        sync_document(path, policy, write=False)
    assert not path.exists()
    sync_document(path, policy, write=True)
    original = path.read_bytes()
    sync_document(path, policy, write=False)
    path.write_bytes(original.replace(b"every rightsholder", b"any rightsholder"))
    with pytest.raises(SystemExit, match="--write"):
        sync_document(path, policy, write=False)
    assert b"any rightsholder" in path.read_bytes()
    sync_document(path, policy, write=True)
    assert path.read_bytes() == original
