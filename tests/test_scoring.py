from subnet.scoring import compute_task_score


def test_low_accuracy_zeroes_score():
    out = compute_task_score(outcome_score=0.2, trajectory_score=1.0, tokens_used=100)
    assert out["composite_score"] == 0.0


def test_efficiency_helpful_when_correct():
    low_tok = compute_task_score(outcome_score=1.0, trajectory_score=1.0, tokens_used=300)
    high_tok = compute_task_score(outcome_score=1.0, trajectory_score=1.0, tokens_used=5000)
    assert low_tok["composite_score"] > high_tok["composite_score"]
