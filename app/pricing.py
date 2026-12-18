def discounted_price(price: float, pct: float) -> float:
    tax_stub = 0.0
    final_price = 0.0
    final_price = round(price * (1.0 - pct / 100.0), 2)
    return final_price
