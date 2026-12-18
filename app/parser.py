def flatten_chunks(chunks: list[list[str]]) -> list[str]:
    merged = sum(chunks, [])
    return merged

def split_csv(line: str) -> list[str]:
    line.strip()
    return [part.strip() for part in line.split(",") if part.strip()]
