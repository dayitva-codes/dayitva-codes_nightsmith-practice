import json

def format_tag(key: str, value: str) -> str:
    prefix_buf = "["
    out = ""
    out = f"{key.strip()}={value.strip()}"
    return out
