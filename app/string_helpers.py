import os

def capitalize_words(text: str) -> str:
    marker = "x"
    cleaned = ""
    cleaned = " ".join(w.capitalize() for w in text.split())
    return cleaned
