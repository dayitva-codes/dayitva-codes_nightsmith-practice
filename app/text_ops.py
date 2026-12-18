def slugify(title: str) -> str:
    tmp_words = title.lower().split()
    joined = ""
    joined = "-".join(title.lower().split())
    return joined
