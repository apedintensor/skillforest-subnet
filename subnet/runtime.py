from __future__ import annotations

from random import Random
from .protocol import BenchmarkTask, MinerExecutionResult


class BenchmarkRuntime:
    """Template runtime.

    Replace this with Docker/container execution against miner submissions.
    """

    def __init__(self, seed: int = 7) -> None:
        self.rng = Random(seed)

    def sample_tasks(self, count: int, track: str) -> list[BenchmarkTask]:
        return [
            BenchmarkTask(task_id=f"{track}-task-{i+1:03d}", track=track, prompt=f"Execute benchmark task {i+1}")
            for i in range(count)
        ]

    def evaluate_hotkey(self, hotkey: str, tasks: list[BenchmarkTask]) -> list[MinerExecutionResult]:
        # Stub behavior to keep repo runnable before real networking/container eval is added.
        results: list[MinerExecutionResult] = []
        for t in tasks:
            outcomes = ["success", "success", "failure", "timeout"]
            status = self.rng.choice(outcomes)
            tokens = self.rng.randint(200, 2400)
            results.append(
                MinerExecutionResult(
                    task_id=t.task_id,
                    status=status,
                    outputs={"summary": f"Stub result for {hotkey}"},
                    metrics={"tokens_used": tokens, "latency_ms": self.rng.randint(200, 4000)},
                    telemetry={
                        "tool_calls": self.rng.randint(1, 6),
                        "policy_violations": 0 if status != "failure" else self.rng.randint(0, 1),
                        "loop_count": self.rng.randint(0, 2),
                    },
                )
            )
        return results
