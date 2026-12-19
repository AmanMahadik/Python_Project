from add import add


def test_add():
    assert add(3, 4) == 7
    assert add(7, 5) == 12
    assert add(0, 0) == 0
    assert add(-1, -2) == -3
