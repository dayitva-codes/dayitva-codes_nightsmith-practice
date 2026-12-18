from app.math_utils import clamp

def test_clamp():
    assert clamp(10, 0, 5) == 5
    assert clamp(-3, 0, 5) == 0
    assert clamp(3, 0, 5) == 3
