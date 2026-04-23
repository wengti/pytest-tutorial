import pytest

from parameterize.main import is_even


@pytest.mark.parametrize(
    "num,output",
    [(0, False), (1, False), (2, True)],
)
def test_is_even(num, output):
    assert is_even(num) == output, f"is_even({num}) should return output."
