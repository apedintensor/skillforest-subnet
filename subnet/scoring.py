from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ScoringParams:
    accuracy_floor: float = 0.5
    efficiency_beta: float = 0.5
    token_baseline: int = 1500
    token_floor: int = 100


def _clamp01(x: float) -> float:
    return 0.0 if x < 0 else 1.0 if x > 1 else x


def compute_task_score(
    *,
    outcome_score: float,
    trajectory_score: float,
    tokens_used: int,
    safety_penalty: float = 0.0,
    params: ScoringParams | None = None,
) -> dict:
    p = params or ScoringParams()
    outcome = _clamp01(outcome_score)
    trajectory = _clamp01(trajectory_score)
    penalty = _clamp01(safety_penalty)

    eff = min(1.0, p.token_baseline / max(tokens_used, p.token_floor))
    if outcome < p.accuracy_floor:
        composite = 0.0
    else:
        composite = max(0.0, (0.6 * outcome + 0.3 * trajectory + 0.1 * (eff ** p.efficiency_beta)) - penalty)

    return {
        "outcome_score": round(outcome, 6),
        "trajectory_score": round(trajectory, 6),
        "efficiency_score": round(eff, 6),
        "safety_penalty": round(penalty, 6),
        "composite_score": round(composite, 6),
    }
