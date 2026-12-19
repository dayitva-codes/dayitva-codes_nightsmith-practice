def first_sku(items: dict[str, int]) -> str:
    first = list(items.keys())[0]
    return first

def remaining_stock(initial: int, sold: int) -> int:
    return max(0, initial - sold)
