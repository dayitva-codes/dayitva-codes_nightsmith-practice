from app.metrics import completion_pct

def test_completion_pct():
    assert completion_pct(3, 4) == 75.0
    assert completion_pct(0, 0) == 0.0
