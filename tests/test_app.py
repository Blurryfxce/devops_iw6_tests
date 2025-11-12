import pytest
from app import add, is_even


def test_add_simple():
    assert add(2, 2) == 4
    assert add(1, 3) == 4
    assert add(10, 11) == 21


def test_add_hard():
    assert add(111, 999) == 1110
    assert add(57239, 9385) == 66624
    assert add(63468823, 9982950) == 73451773


@pytest.mark.parametrize("value, expected", [
    (1, False),
    (2, True),
    (74681, False),
    (3, False),
    (35818, True)
])
def test_is_even(value, expected):
    assert is_even(value) == expected
