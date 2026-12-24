def integer_magnitude(value: int) -> int:
    """Return the magnitude of an integer."""
    return -value if value < 0 else value


def test_integer_magnitude() -> None:
    assert integer_magnitude(-3) == 3
    assert integer_magnitude(0) == 0
    assert integer_magnitude(3) == 3
    value = 2 ** 64
    assert integer_magnitude(-value) == value
