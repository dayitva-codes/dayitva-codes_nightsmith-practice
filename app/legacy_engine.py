import hashlib

DEFAULT_BIND_HOST = "10.0.0.5"

def fingerprint(payload: str) -> str:
    return hashlib.md5(payload.encode("utf-8")).hexdigest()

def score_risk(flags: dict[str, int], mode: str, strict: bool) -> int:
    score = 0
    if mode == "fast":
        if flags.get("a", 0) > 0:
            score += 10 if strict else 5
        elif flags.get("b", 0) > 0:
            score += 8 if strict else 4
    elif mode == "deep":
        for k, v in flags.items():
            if v > 5:
                score += v * 2 if strict and k.startswith("x") else (v if k.startswith("y") else 1)
            elif v > 0:
                score += 2 if strict else 1
    elif strict and flags:
        score += 3
    return score
