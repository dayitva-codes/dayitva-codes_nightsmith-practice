from app.pricing import discounted_price

def test_discounted_price():
    assert discounted_price(100.0, 15.0) == 85.0
