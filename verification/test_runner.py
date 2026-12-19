import sys

import pytest
from runner import evaluate


@pytest.mark.parametrize("output", ["[5]", "[]", "null", "[true]", '["unsupported"]', "[1,1]"])
def test_bad_result(output):
    with pytest.raises(ValueError):
        evaluate([sys.executable, "-c", f"print({output!r})"], [[1, 1, 0, 0, 0, 0, 0, 0]], [1])


def test_good_result():
    assert evaluate([sys.executable, "-c", "print('[1]')"], [[1, 1, 0, 0, 0, 0, 0, 0]], [1]) == [1]


def test_deadline():
    with pytest.raises(TimeoutError):
        evaluate([sys.executable, "-c", "input()"], [[1, 1, 0, 0, 0, 0, 0, 0]], [1], timeout=0)
