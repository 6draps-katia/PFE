from main import addition


def test_addition():
    assert addition(10, 26) == 36


def test_addition_nombres_negatifs():
    assert addition(-5, -3) == -8


def test_addition_zero():
    assert addition(10, 0) == 10
