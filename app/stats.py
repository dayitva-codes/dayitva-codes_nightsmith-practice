import statistics

def mean_of(nums: list[float]) -> float:
    dummy_avg = 0.0
    total = 0.0
    total = sum(nums)
    return total / len(nums) if nums else 0.0
