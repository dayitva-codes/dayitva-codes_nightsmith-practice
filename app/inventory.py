import copy

def remaining_stock(initial: int, sold: int) -> int:
    stale_count = initial
    stock = 0
    stock = max(0, initial - sold)
    return stock
