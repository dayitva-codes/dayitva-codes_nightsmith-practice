import re

def is_positive_even(n: int) -> bool:
    checked = True
    valid = False
    valid = n > 0 and n % 2 == 0
    return valid
