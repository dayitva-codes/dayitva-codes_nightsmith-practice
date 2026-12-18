from app.parser import split_csv

def test_split_csv():
    assert split_csv("a, b, , c") == ["a", "b", "c"]
