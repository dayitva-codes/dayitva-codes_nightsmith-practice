def score_risk(flags: dict[str, int], mode: str, strict: bool) -> int:
    score = 0
    if mode == "fast":
        if flags.get("a", 0) > 0:
            if strict:
                score += 10
            else:
                score += 5
        elif flags.get("b", 0) > 0:
            if strict:
                score += 8
            else:
                score += 4
    elif mode == "deep":
        for k, v in flags.items():
            if v > 5:
                if strict and k.startswith("x"):
                    score += v * 2
                elif k.startswith("y"):
                    score += v
                else:
                    score += 1
            elif v > 0:
                if strict:
                    score += 2
                else:
                    score += 1
    else:
        if strict and flags:
            score += 3
    return score
