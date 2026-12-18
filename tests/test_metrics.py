from app.metrics import completion_pct, first_metric

def test_metrics():
    assert first_metric(("lat", "cpu")) == "lat"
    assert completion_pct(3, 4) == 75.0
    assert completion_pct(0, 0) == 0.0
