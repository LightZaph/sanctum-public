from sanctum_public import evaluate_policy


def test_blocks_when_not_human_validated() -> None:
    result = evaluate_policy(human_validated=False, similarity_score=0.99)
    assert result.allow is False
    assert "human validation" in result.reason


def test_blocks_when_similarity_is_low() -> None:
    result = evaluate_policy(human_validated=True, similarity_score=0.80, min_similarity=0.92)
    assert result.allow is False
    assert "similarity" in result.reason


def test_allows_when_all_conditions_pass() -> None:
    result = evaluate_policy(human_validated=True, similarity_score=0.95, min_similarity=0.92)
    assert result.allow is True
    assert "passed" in result.reason
