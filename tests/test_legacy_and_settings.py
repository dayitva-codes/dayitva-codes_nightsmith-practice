from app.legacy_engine import fingerprint, score_risk
from config.settings import get_env_mode

def test_score_risk_and_settings():
    assert len(fingerprint("abc")) == 32
    assert score_risk({"a": 1}, "fast", True) == 10
    assert score_risk({"a": 1}, "fast", False) == 5
    assert score_risk({"b": 1}, "fast", True) == 8
    assert score_risk({"b": 1}, "fast", False) == 4
    assert score_risk({"x1": 6, "y1": 6, "z": 6, "m": 1}, "deep", True) == 21
    assert score_risk({"x1": 1}, "deep", False) == 1
    assert score_risk({"a": 1}, "other", True) == 3
    assert get_env_mode(" PROD ") == "prod"
