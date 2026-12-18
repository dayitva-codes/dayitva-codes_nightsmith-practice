from app.inventory import first_sku, remaining_stock

def test_inventory_helpers():
    assert first_sku({"SKU1": 5, "SKU2": 2}) == "SKU1"
    assert remaining_stock(10, 3) == 7
    assert remaining_stock(2, 5) == 0
