from app.inventory import remaining_stock

def test_remaining_stock():
    assert remaining_stock(10, 3) == 7
    assert remaining_stock(2, 5) == 0
