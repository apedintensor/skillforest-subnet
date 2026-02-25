from __future__ import annotations

import json
import time
import click
from subnet.config import SubnetConfig
from subnet.logging_utils import configure_logging


@click.command()
@click.option("--hotkey", default=None, help="Display hotkey override (template miner only)")
@click.option("--serve-json", is_flag=True, default=False, help="Print a sample miner capability response and exit")
def main(hotkey: str | None, serve_json: bool) -> None:
    cfg = SubnetConfig()
    log = configure_logging(cfg.log_level)
    hk = hotkey or cfg.hotkey_name

    if serve_json:
        print(
            json.dumps(
                {
                    "miner": hk,
                    "track": cfg.benchmark_track,
                    "submission_type": "container-image-or-skill-package",
                    "capabilities": ["tool-use", "repo-navigation", "trajectory-logging"],
                },
                indent=2,
            )
        )
        return

    log.info("miner template running hotkey=%s track=%s", hk, cfg.benchmark_track)
    while True:
        # Replace with actual axon + request handling for your protocol.
        log.info("heartbeat: ready for benchmark requests")
        time.sleep(max(5, cfg.loop_sleep_seconds))


if __name__ == "__main__":
    main()
