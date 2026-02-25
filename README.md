# Skillforest Subnet

Bittensor subnet repository for evaluating miner-submitted agent skill improvements (accuracy, trajectory quality, and token efficiency).

This repo is intentionally separated from the customer-facing website. It contains only subnet/evaluator/miner runtime code and benchmark scoring hooks.

## What this repo is for

- `validator.py`: validator loop and weight setting
- `miner.py`: miner process template / submission interface
- `subnet/`: protocol, config, scoring, runtime helpers
- `docs/`: subnet-specific architecture and benchmark rules

## Quickstart

1. Copy env file
```bash
cp .env.example .env
```

2. Install dependencies (recommended)
```bash
uv sync
```

3. Run validator (dry scoring / template mode)
```bash
uv run python validator.py --help
uv run python validator.py
```

4. Run miner template
```bash
uv run python miner.py --help
uv run python miner.py
```

## Repo layout

- `validator.py` / `miner.py`: process entrypoints
- `subnet/config.py`: environment + CLI config
- `subnet/protocol.py`: benchmark request/response contracts
- `subnet/scoring.py`: outcome/trajectory/efficiency scoring
- `subnet/runtime.py`: local benchmark runtime stub (replace with container execution)
- `docs/BENCHMARKING.md`: scoring policy and anti-gaming notes

## Next steps for production

- Replace `subnet/runtime.py` stub with containerized execution (Docker/Basilica)
- Integrate actual on-chain query/forward logic for miner evaluations
- Persist evaluation telemetry and EMA scores
- Add sandbox/network policy enforcement
