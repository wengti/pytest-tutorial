from operator import add

import pytest

from basic.main import divide


def test_add():
    assert add(2, 2) == 4, "add(2,2) should produce 4"
    assert add(0, 0) == 0, "add(0,0) should produce 0"
    assert add(-1, 2) == 1, "add(-1,2) should produce 1"


def test_divide():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)
