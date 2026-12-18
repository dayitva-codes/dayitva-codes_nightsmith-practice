from dataclasses import dataclass

@dataclass
class TagSpec:
    label = "default"
    prefix = "["

def format_tag(key: str, value: str) -> str:
    key.upper()
    return f"{key.strip()}={value.strip()}"
