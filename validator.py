from __future__ import annotations

import time
import click

try:
    import bittensor as bt
    from bittensor_wallet import Wallet
except Exception:  # pragma: no cover - allows dry-run template use without runtime deps fully configured
    bt = None
    Wallet = None

from subnet.config import SubnetConfig
from subnet.logging_utils import configure_logging
from subnet.runtime import BenchmarkRuntime
from subnet.scoring import ScoringParams, compute_task_score


@click.command()
@click.option("--network", default=None, help="Override NETWORK")
@click.option("--netuid", type=int, default=None, help="Override NETUID")
@click.option("--dry-run", is_flag=True, default=False, help="Skip on-chain weight setting")
def main(network: str | None, netuid: int | None, dry_run: bool) -> None:
    cfg = SubnetConfig()
    if network:
        cfg.network = network
    if netuid is not None:
        cfg.netuid = netuid
    if dry_run:
        cfg.enable_set_weights = False

    log = configure_logging(cfg.log_level)
    log.info("validator starting network=%s netuid=%s dry_run=%s", cfg.network, cfg.netuid, not cfg.enable_set_weights)

    runtime = BenchmarkRuntime(seed=42)
    scoring_params = ScoringParams(
        accuracy_floor=cfg.accuracy_floor,
        efficiency_beta=cfg.efficiency_beta,
        token_baseline=cfg.token_baseline,
        token_floor=cfg.token_floor,
    )

    subtensor = None
    wallet = None
    metagraph = None
    my_uid = None
    if bt is not None and Wallet is not None:
        try:
            wallet = Wallet(name=cfg.wallet_name, hotkey=cfg.hotkey_name)
            subtensor = bt.Subtensor(network=cfg.network)
            metagraph = bt.Metagraph(netuid=cfg.netuid, network=cfg.network)
            metagraph.sync(subtensor=subtensor)
            hk = wallet.hotkey.ss58_address
            if hk in metagraph.hotkeys:
                my_uid = metagraph.hotkeys.index(hk)
                log.info("validator hotkey registered uid=%s", my_uid)
            else:
                log.warning("hotkey not registered on netuid=%s", cfg.netuid)
        except Exception as exc:
            log.warning("chain init unavailable, continuing template mode: %s", exc)

    while True:
        # TODO: replace with actual miner discovery/forward calls via dendrite + container benchmark execution.
        candidate_hotkeys = [f"miner-hotkey-{i}" for i in range(1, 6)]
        tasks = runtime.sample_tasks(cfg.task_sample_size, cfg.benchmark_track)
        aggregate_scores: list[tuple[str, float]] = []

        for hotkey in candidate_hotkeys:
            results = runtime.evaluate_hotkey(hotkey, tasks)
            comps: list[float] = []
            for r in results:
                status = r.status
                outcome = 1.0 if status == "success" else 0.0
                traj = max(0.0, 1.0 - (r.telemetry.get("loop_count", 0) * 0.1) - (r.telemetry.get("policy_violations", 0) * 0.5))
                score = compute_task_score(
                    outcome_score=outcome,
                    trajectory_score=traj,
                    tokens_used=int(r.metrics.get("tokens_used", cfg.token_baseline)),
                    safety_penalty=0.5 if int(r.telemetry.get("policy_violations", 0)) > 0 else 0.0,
                    params=scoring_params,
                )
                comps.append(score["composite_score"])
            agg = round(sum(comps) / max(1, len(comps)), 6)
            aggregate_scores.append((hotkey, agg))

        aggregate_scores.sort(key=lambda x: x[1], reverse=True)
        log.info("top miner scores: %s", aggregate_scores[:3])

        if cfg.enable_set_weights and subtensor is not None and wallet is not None and metagraph is not None:
            # Placeholder mapping. Replace with actual hotkey->uid filtering for live subnet.
            log.warning("ENABLE_SET_WEIGHTS=true but weight mapping is template-only. Implement real uid mapping before production.")

        time.sleep(cfg.loop_sleep_seconds)


if __name__ == "__main__":
    main()
