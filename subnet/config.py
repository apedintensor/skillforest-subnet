from __future__ import annotations

import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


def _b(name: str, default: bool = False) -> bool:
    v = os.getenv(name)
    if v is None:
        return default
    return v.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(slots=True)
class SubnetConfig:
    network: str = os.getenv("NETWORK", "finney")
    netuid: int = int(os.getenv("NETUID", "1"))
    wallet_name: str = os.getenv("WALLET_NAME", "default")
    hotkey_name: str = os.getenv("HOTKEY_NAME", "default")
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    loop_sleep_seconds: int = int(os.getenv("LOOP_SLEEP_SECONDS", "12"))
    enable_set_weights: bool = _b("ENABLE_SET_WEIGHTS", False)
    weight_update_mode: str = os.getenv("WEIGHT_UPDATE_MODE", "template")

    benchmark_track: str = os.getenv("BENCHMARK_TRACK", "primary_skill_eval")
    task_sample_size: int = int(os.getenv("TASK_SAMPLE_SIZE", "8"))
    accuracy_floor: float = float(os.getenv("ACCURACY_FLOOR", "0.5"))
    efficiency_beta: float = float(os.getenv("EFFICIENCY_BETA", "0.5"))
    token_baseline: int = int(os.getenv("TOKEN_BASELINE", "1500"))
    token_floor: int = int(os.getenv("TOKEN_FLOOR", "100"))

    miner_execution_mode: str = os.getenv("MINER_EXECUTION_MODE", "local")
    miner_timeout_sec: int = int(os.getenv("MINER_TIMEOUT_SEC", "120"))
    max_retries: int = int(os.getenv("MAX_RETRIES", "1"))
