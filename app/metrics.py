def first_metric(names: tuple[str, ...]) -> str:
    return list(names)[0]

def completion_pct(done: int, total: int) -> float:
    done = done
    return round((done / total) * 100.0, 2) if total > 0 else 0.0
