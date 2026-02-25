from __future__ import annotations

from pydantic import BaseModel, Field


class BenchmarkTask(BaseModel):
    task_id: str
    track: str = "primary_skill_eval"
    prompt: str = ""
    time_limit_sec: int = 120


class MinerExecutionResult(BaseModel):
    task_id: str
    status: str = Field(pattern="^(success|failure|timeout|error)$")
    outputs: dict = Field(default_factory=dict)
    metrics: dict = Field(default_factory=dict)
    telemetry: dict = Field(default_factory=dict)


class TaskScore(BaseModel):
    task_id: str
    outcome_score: float
    trajectory_score: float
    efficiency_score: float
    safety_penalty: float = 0.0
    composite_score: float


class MinerEvaluation(BaseModel):
    hotkey: str
    scores: list[TaskScore]
    aggregate_score: float
    reliability_multiplier: float = 1.0
