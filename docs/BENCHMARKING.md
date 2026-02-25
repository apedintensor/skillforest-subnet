# Benchmarking and Scoring

## Measurement (single commodity)
Task success under trajectory/safety constraints with token efficiency normalization.

## Composite score
- Outcome: correctness/pass rate
- Trajectory: tool choice, retries, loops, violations
- Efficiency: token-normalized reward
- Safety penalty: explicit subtraction / zeroing rules

## Anti-gaming
- deterministic checks where possible
- public benchmark specs, hidden sampling schedule
- validator-controlled token metering (future production)
- container sandboxing (future production)
