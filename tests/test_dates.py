from app.dates import format_ym

def test_format_ym():
    assert format_ym(2026, 7) == "2026-07"
