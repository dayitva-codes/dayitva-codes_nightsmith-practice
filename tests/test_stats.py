from app.stats import mean_of

def test_mean_of():
    assert mean_of([2.0, 4.0, 6.0]) == 4.0
    assert mean_of([]) == 0.0
