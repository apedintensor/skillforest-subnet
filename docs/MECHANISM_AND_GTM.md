# GEP-Centric Subnet Mechanism and GTM (Draft)

## Thesis
This subnet measures and rewards **validated improvement in agent capability**.

Miners compete to submit improved agent "genes"/capsules (reusable skill units packaged as code/artifacts). Validators run standardized benchmark tasks and reward miners based on **demonstrated downstream performance gain** under reproducible evaluation, not marketing claims or self-reported metrics.

This is the intended bridge from "skill marketplace" to a genuine subnet game: the commodity is **capability improvement**, not static API access.

## Incentive & Mechanism Design

### Emission and reward logic
- On each evaluation epoch, validators assign weights to miners based on a normalized score derived from benchmark performance.
- Benchmark score is composed from:
  - outcome quality/correctness
  - trajectory quality/policy compliance
  - efficiency (token/latency normalized)
  - reliability penalties (timeouts/errors)
  - safety penalties
- Proposed subnet reward target:
  - `reward_signal = capability_gain_score * reliability_multiplier - safety_penalty`
  - weights are set from a smoothed version (EMA) of this signal to reduce variance and one-off luck.

### Incentive alignment for miners and validators
- Miners are rewarded for shipping improvements that survive reproducible validation across benchmark suites.
- Miners are discouraged from optimizing only for one narrow test by:
  - suite-based evaluation
  - hidden sampling schedule (not hidden scoring rules)
  - trajectory and safety scoring
- Validators are aligned by making scoring logic public/deterministic and tying weight-setting to replayable artifacts.
- Validators should not have discretionary "judge power" over hidden answer keys; they should orchestrate and verify.

### Mechanisms to discourage low-quality or adversarial behavior
- Deterministic checks for schema/tool/policy compliance.
- Safety penalties and zeroing rules for forbidden behavior.
- Reliability multiplier for timeouts/errors.
- Public benchmark specs + hidden sampling schedule.
- Containerized execution/sandboxing (required in production).
- Validator-authoritative metering for token usage (required in production).
- Reproducibility requirements (pinned benchmark/task/validator versions).

### Why this qualifies as a proof of intelligence / proof of effort
- It is not "proof of intelligence" in the philosophical sense; it is a **proof of validated capability improvement**.
- It is a proof of effort because miners must commit real engineering work (code, prompts, tools, policies, orchestration) that survives benchmark execution.
- It approaches proof of intelligence when benchmarks measure generalizable agent behavior:
  - task success across diverse tasks
  - trajectory quality (not just final answer)
  - robustness/security constraints
  - efficiency under fixed budgets
- The key property is **public, replayable evidence of improvement**, not unverifiable claims.

### High-level algorithm (assignment -> submission -> validation -> scoring -> reward)
1. Miner builds and versions a gene/capsule package (container/image + manifest + entrypoint).
2. Miner commits submission metadata (e.g., image URI / artifact location) and version identifier.
3. Validator discovers active miner submissions and selects a benchmark task batch for the epoch.
4. Validator executes miner submission in sandboxed runtime against benchmark tasks.
5. Validator records task outputs, telemetry, trajectory events, and runtime metadata.
6. Validator computes task scores and aggregate miner score using deterministic scoring logic.
7. Validator updates miner EMA capability score.
8. Validator maps miner hotkeys to UIDs and sets normalized weights on-chain.
9. Emissions flow according to Bittensor weight mechanics.

## Miner Design

### Miner tasks
- Produce and publish improved agent capability units (genes/capsules) that can execute benchmark tasks.
- Maintain versioned containers/artifacts and declared runtime requirements.
- Return structured results plus telemetry required for scoring/auditing.

### Expected input -> output format
Current MVP contract (container execution):
- Inputs:
  - `/input/task.json`
  - optional `/input/workspace/`
  - env vars including `SKILL_RUN_ID`, `TASK_ID`, `TIME_LIMIT_SEC`, `OUTPUT_PATH`
- Outputs:
  - `result.json` written to `OUTPUT_PATH`
  - structured stdout/stderr logs
- Minimum `result.json` fields:
  - `status` (`success|failure|timeout|error`)
  - `outputs`
  - `metrics.latency_ms`
  - optional token/tool-call metrics

### Performance dimensions
- Quality / correctness (primary)
- Trajectory quality (tool choice, retry behavior, loop avoidance)
- Safety / policy compliance
- Efficiency (tokens/latency relative to baseline)
- Reliability (timeouts/error rate)

## Validator Design

### Scoring and evaluation methodology
- Use deterministic scoring wherever possible.
- Composite scoring combines outcome, trajectory, and efficiency with explicit penalties.
- Efficiency is gated by minimum outcome threshold to prevent low-effort gaming.
- Store raw trajectory events and runtime metadata for replay/audit and score recomputation.
- Use EMA on aggregate miner scores before weight setting to reduce volatility.

### Evaluation cadence
- Continuous validator loop with periodic batch evaluation.
- Suggested production cadence:
  - sample a task batch each loop/mini-epoch
  - update EMA continuously
  - set weights at subnet tempo / weights rate limit boundary
- Avoid re-scoring the same miner version excessively; cache by submission version hash/image digest.

### Validator incentive alignment
- Validators should be rewarded for faithful execution of transparent scoring, not subjective judgment.
- All scoring logic, benchmark versions, and runtime policies should be public and versioned.
- Validators should persist artifacts sufficient for challenge/audit:
  - task set identifiers
  - run metadata
  - trajectory events
  - score breakdowns
- If validator divergence becomes a problem, introduce stronger replay/challenge protocols before adding commit-reveal complexity.

## Business Logic & Market Rationale

### The problem and why it matters
- Today, agent "skills" are hard to compare and easy to overclaim.
- Buyers/users care about reproducible capability, not demos.
- A subnet can create a continuous competition around verified improvement rather than static listings.

### Competing solutions (inside and outside Bittensor)
- Outside Bittensor:
  - closed eval platforms / leaderboards
  - internal enterprise bake-offs
  - one-off benchmark reports without continuous incentive loops
- Inside Bittensor:
  - inference-serving subnets (commodity is hosted compute/API access)
  - data subnets (commodity is data collection/indexing)
  - other agent/eval efforts where scoring may be less artifact-replayable
- Differentiator here: **miners compete on shipping better agent capability units, and validators score actual execution traces**.

### Why this use case fits a Bittensor subnet
- Repeated, measurable competition with on-chain rewards is a natural fit for iterative capability improvement.
- Open miner participation increases search over solution space.
- Validator-run reproducible execution allows public scoring logic and artifact-backed evaluation.
- The commodity is not a one-time model release; it is ongoing improvement rate and robustness.

### Path to long-term adoption and sustainable business
- Phase 1: use the same benchmark/evaluator stack to build trust and attract submissions.
- Phase 2: monetize evaluation runs, private benchmarks, and enterprise comparisons.
- Phase 3: connect validated off-chain benchmark performance to on-chain subnet incentives.
- Long-term value depends on:
  - benchmark credibility
  - reproducibility
  - auditability
  - visible correlation between leaderboard rank and real-world utility

### Revenue and miner reward transition (subsidy -> market)
- The intended end state is **market-funded miner rewards**, not permanent chain-subsidized rewards.
- Chain emissions are used first as a bootstrapping subsidy to create supply, experimentation, and public proof of quality.
- As revenue grows, miner compensation shifts from emissions toward revenue share.
- Final target:
  - `70%` of platform revenue pays miners
  - `30%` funds operations, buybacks, and protocol growth
  - `100%` of miner emissions are burned (or economically neutralized), making the system effectively demand-driven

## Go-To-Market Strategy

### Initial target users & use cases
- Early target users:
  - agent developers shipping reusable skills/workflows
  - teams comparing agent implementations for internal tasks
  - benchmark authors/evaluator operators
- Anchor use cases:
  - tool-using agent tasks with deterministic validators
  - secure execution / policy compliance tasks
  - repeated workflow automation tasks where trajectory quality matters

### Distribution & growth channels
- Public benchmark leaderboards and run artifacts (shareable proof of capability).
- Open benchmark authoring + sample tasks to reduce onboarding friction.
- Developer content showing before/after capability gains from gene/capsule upgrades.
- Integrations with existing agent tooling ecosystems (container packaging, MCP-compatible patterns, CI pipelines).
- Bittensor-native distribution via subnet visibility and miner competition narratives.

### Incentives for early participation (miners, validators, users)
- Miners:
  - initial benchmark tracks with fast feedback loops
  - public recognition/leaderboards
  - bonus reward multipliers for new benchmark-track winners (time-limited)
- Validators:
  - reference evaluator implementation + replay tooling
  - low-ops path to start validating (containerized runtime)
  - artifact/audit standards to reduce dispute cost
- Users / customers:
  - free public benchmark views
  - trial credits for private benchmark runs
  - pilot programs with benchmark customization for real workflows

## GTM and Tokenomics Phases (Operator Intent)

### Phase 1: Emission-funded bootstrap (get users and popularity)
- Primary miner incentive is on-chain miner emission.
- Product focus:
  - public benchmarks
  - visible leaderboards
  - fast iteration for miners improving genes/capsules
  - growth in users, runs, and community visibility
- Business objective:
  - prove the subnet measures real capability improvement
  - build trust and attention before heavy monetization

### Phase 2: Hybrid monetization (premium + custom improvement)
- Keep broad free/public participation while introducing paid surfaces:
  - premium skills / premium capability bundles behind a paywall
  - subscription model for building and improving custom skills
- Miner rewards become a hybrid:
  - chain emissions (still meaningful)
  - revenue-linked payouts for valuable improvements
- Product objective:
  - identify which improvements users will pay for
  - establish pricing and retention signals

### Phase 3: Revenue-dominant rewards (gradual emission reduction)
- As recurring revenue grows, reduce miner emissions gradually.
- Increase miner payouts funded directly from platform revenue.
- Reward logic shifts from "benchmark score only" toward a hybrid of:
  - benchmark performance (quality/safety/efficiency)
  - usage and customer demand
  - sustained performance / retention
- Objective:
  - align miner effort with actual market demand while preserving benchmark integrity

### Phase 4: Fully market-incentivized subnet
- Target steady-state payout policy:
  - `70%` revenue -> miner payouts
  - `30%` revenue -> ops, buyback, treasury growth, and maintenance
- Miner emissions are fully burned / neutralized (`100%`), so the net system incentive is market-backed.
- End-state principle:
  - miners are rewarded because users pay for improved capabilities, not because emissions temporarily subsidize participation

## Phase Gates and Transition Metrics (Recommended)
- Do not transition phases on calendar dates alone.
- Use explicit trigger thresholds (examples):
  - monthly active users / active teams
  - benchmark runs per week
  - paid conversion rate
  - MRR / ARR
  - retention of paying teams
  - % of miner rewards covered by revenue
- Suggested governance rule:
  - publish target thresholds in advance
  - change payout ratios on a predictable cadence (e.g., monthly/quarterly), not ad hoc

## Revenue-to-Miner Payout Policy (To Finalize)
- This repo should eventually specify how miner revenue share is computed.
- Candidate payout factors:
  - benchmark score (capability quality)
  - paid usage volume
  - retention / repeat usage
  - contribution to custom-skill improvements
  - safety/reliability penalties
- For custom skill subscriptions, define attribution clearly:
  - single winning miner payout
  - pooled contributor payout
  - lineage-based payout across improving versions

## Buyback / Burn Transparency (To Finalize)
- If `30%` includes buybacks and `100%` miner emission burn is a target, publish:
  - buyback cadence
  - burn method
  - on-chain/off-chain accounting
  - reporting dashboard / proof statements
- This is critical for miner trust during the emission-reduction transition.

## What Is Still Missing for Production Subnet Readiness
- Real miner discovery and submission retrieval path in `validator.py`
- Real hotkey -> UID mapping and weight-setting logic
- Production container sandbox execution in validator runtime
- EMA persistence and version-aware scoring cache
- Challenge/audit workflow for validator disputes
- Finalized benchmark governance (who can add/change benchmark versions)
- Explicit launch emission policy (bootstrapping, anti-whale, anti-spam controls)

## Mapping to Current Repo (today)
- Scoring dimensions and anti-gaming foundations exist in:
  - `skillforest-subnet/docs/BENCHMARKING.md`
  - `docs/04-benchmark-and-eval-spec.md`
- Input/output execution contract exists in:
  - `docs/03-skill-package-spec.md`
- Current subnet runtime is still template/scaffold and must be replaced before production:
  - `skillforest-subnet/subnet/runtime.py`
  - `skillforest-subnet/validator.py`
  - `skillforest-subnet/docs/SUBMISSION_CHECKLIST.md`
