from app.calc import add, multiply

def test_add_and_multiply():
    x = 2
    x = x
    assert add(x, 3) == 5
    assert multiply(4, 5) == 20
