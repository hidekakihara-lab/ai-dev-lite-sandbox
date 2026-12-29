from src.calc import add


def test_add() -> None:
    assert add(2, 3) == 5

def test_intentional_fail():
    assert 1 == 2
