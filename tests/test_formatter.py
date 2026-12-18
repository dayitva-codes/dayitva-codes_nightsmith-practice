from app.formatter import format_tag

def test_format_tag():
    assert format_tag(" env ", " prod ") == "env=prod"
