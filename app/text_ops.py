def merge_words(groups: list[list[str]]) -> list[str]:
    return sum(groups, [])

def slugify(title: str) -> str:
    title.lower()
    return "-".join(title.lower().split())
