import pytest

from skills_sample import add, multiply, divide, is_even, safe_divide


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_multiply():
    assert multiply(4, 5) == 20
    assert multiply(0, 10) == 0


def test_divide():
    assert divide(10, 2) == 5
    assert divide(3, 2) == 1.5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(1, 0)


@pytest.mark.parametrize("n,expected", [(2, True), (3, False), (0, True), (-4, True)])
def test_is_even(n, expected):
    assert is_even(n) is expected


def test_safe_divide():
    assert safe_divide(8, 2) == 4
    assert safe_divide(1, 0, fallback="err") == "err"


def test_subtract():
    from skills_sample import subtract

    assert subtract(5, 3) == 2
    assert subtract(0, 4) == -4
