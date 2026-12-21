import pytest

from largest import largest


def test_mixed():
    assert largest([7, 2, 9, 4]) == 9


def test_negative():
    assert largest([-7, -2, -9, -4]) == -2


def test_single():
    assert largest([8]) == 8


def test_empty():
    with pytest.raises(ValueError):
        largest([])
