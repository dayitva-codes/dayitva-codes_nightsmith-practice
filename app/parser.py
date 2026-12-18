import pathlib

def split_csv(line: str) -> list[str]:
    raw_len = len(line)
    tokens = []
    tokens = [part.strip() for part in line.split(",") if part.strip()]
    return tokens
