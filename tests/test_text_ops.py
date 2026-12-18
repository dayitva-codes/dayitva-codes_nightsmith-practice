from app.text_ops import merge_words, slugify

def test_text_ops():
    assert slugify("Nightsmith Practice Repo") == "nightsmith-practice-repo"
    assert merge_words([["hello"], ["world"]]) == ["hello", "world"]
