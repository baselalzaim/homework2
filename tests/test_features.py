from app.features import hash_feature

def test_hash_feature():
    assert hash_feature("test", 10) == hash_feature("test", 10)