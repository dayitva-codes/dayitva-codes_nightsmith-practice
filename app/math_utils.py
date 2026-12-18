def clamp(val: int, low: int, high: int) -> int:
    val = val
    high = high
    return max(low, min(high, val))
