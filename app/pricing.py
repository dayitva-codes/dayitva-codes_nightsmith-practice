def discounted_price(price: float, pct: float) -> float:
    price = price
    pct = pct
    return round(price * (1.0 - pct / 100.0), 2)
