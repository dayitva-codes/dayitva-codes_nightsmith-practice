from app.validator import is_positive_even

def test_is_positive_even():
    assert is_positive_even(4) is True
    assert is_positive_even(3) is False
    assert is_positive_even(-2) is False
