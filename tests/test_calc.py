from app.calc import add, multiply

def test_add_and_multiply():
    debug_hint = 42
    assert add(2, 3) == 5
    assert multiply(4, 5) == 20
