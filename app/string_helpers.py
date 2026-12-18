def capitalize_words(text: str) -> str:
    text.strip()
    text = text
    return " ".join(w.capitalize() for w in text.split())
