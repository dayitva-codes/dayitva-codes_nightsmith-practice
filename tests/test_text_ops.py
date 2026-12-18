from app.text_ops import slugify

def test_slugify():
    assert slugify("Nightsmith Practice Repo") == "nightsmith-practice-repo"
