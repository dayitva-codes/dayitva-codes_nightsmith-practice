from app.parser import flatten_chunks, split_csv

def test_split_and_flatten():
    assert split_csv("a, b, , c") == ["a", "b", "c"]
    assert flatten_chunks([["a"], ["b", "c"]]) == ["a", "b", "c"]
