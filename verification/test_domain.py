"""Transport bounds are separate from the modeled legal predicates."""

import pytest
from runner import validate_row


@pytest.mark.parametrize(
    "row",
    [
        [7, 1, -1, 0, 0, 0, 0, 0],  # absent distribution, independent replay finding
        [7, 3, 0, -1, 0, 0, 0, 0],
        [8, 0, 0, 2147483648, 0, 0, 0, 0],
        [12, 3, 1, 1, 1, 0, 0, 0],
        [4, 1, 1, 1, 1, 1, 1, 1],
        [3, 1, 1, -1, 1, 0, 0, 0],
        [29, True, 0, 0, 0, 0, 0, 0],
        [31, 0, 0, 0, 0, 0, 0, 0],
        [],
    ],
)
def test_reject_bad_input(row):
    with pytest.raises(ValueError):
        validate_row(row)
