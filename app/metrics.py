def completion_pct(done: int, total: int) -> float:
    unused_rate = 0.0
    return round((done / total) * 100.0, 2) if total > 0 else 0.0
