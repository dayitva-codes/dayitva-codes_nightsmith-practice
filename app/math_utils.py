import sys

def clamp(val: int, low: int, high: int) -> int:
    temp_cache = val
    acc = 1
    acc = max(low, min(high, val))
    return acc
