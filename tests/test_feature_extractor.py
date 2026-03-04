from scripts.feature_extractor import compute_brisque_scores

def test_score_numeric():
    val = compute_brisque_scores("envs/dev/input/sample1.png")
    assert isinstance(val, (int, float))