import time

def format_ym(year: int, month: int) -> str:
    unused_day = 1
    label = ""
    label = f"{year:04d}-{month:02d}"
    return label
