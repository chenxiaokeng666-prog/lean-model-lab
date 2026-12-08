# Lean Model Lab outcome roadmap

Generated from [plan/tasks.json](plan/tasks.json); edit the canonical ledger, then run `python3 tools/generate_plan.py`. Task states and evidence live in that ledger; [STATUS.md](STATUS.md) summarizes the root execution evidence. Native publication is separate.


## 12-Month Vision: What Changes for Users

Today, breakthroughs in LLM architectures, optimizers, and inference mechanisms are locked behind $10M+ frontier clusters and polluted by irreproducible hype—papers cherry-pick benchmarks, hide compilation/warmup/eval costs, and leave independent researchers unable to verify or compete with claims of 10x gains. In 12 months, Lean Model Lab changes the game: a single independent researcher or ML/systems engineer on a laptop or one consumer GPU can propose a radical architecture, optimizer, or serving mechanism, falsify weak assumptions in seconds, run matched local training or inference experiments with zero hidden costs, and publish an auditable discovery bundle that any skeptic can reproduce in one command.


### North Star Target (Month 12)

Make a single independent researcher on a laptop or one consumer GPU capable of discovering, proving, or refuting a 10x frontier leap in LLM training or inference—combining an open, anti-gaming research platform (50+ cataloged techniques, immutable recipes, automated falsifiers, offline workbenches) with a local-first model-training lab (small-to-any-size scaling ladder for new architectures and optimization rules), culminating in 10+ independently reproduced community studies and at least one independently confirmed mechanism that beats the strongest known baseline combination by >=2x efficiency at matched quality or statistically significant held-out quality gain at fixed compute.


- **Primary users & contributors:** Independent researchers and ML/systems engineers who want to test efficiency and quality ideas without hype and reproduce studies on modest hardware (CPU or a single GPU).

- **Public v1.0 proof bar:** An external contributor can clone the repository, run the full workflow (catalog -> proposal -> recipe -> evaluation/workbench) smoothly, and reproduce at least one bounded study with verifiable costs and quality.

- **Out of scope (current stage):** Paid cloud or GPU spend, distributed multi-node clusters or training frontier-scale LLMs at this stage, and multi-user SaaS dashboards (100% local-first and offline-reproducible).


### What Must Be True to Hit This

- Zero-friction onboarding: a fresh clone verifies environment, plan lineage, and the full model-free workflow in under 15 seconds, and reproduces a frozen study in one command.

- One immutable contract spans scale: an architecture or optimizer idea proven on a 100K-param pure-Python CPU toy runs unmodified on a 10M-150M+ single-GPU PyTorch/MLX model, and scales cleanly whenever external contributors bring larger hardware.

- Ironclad anti-gaming evaluators guard both training (rejecting train/val leakage, dropped steps, hidden eval/compile time, silent NaN recovery, seed cherry-picking) and inference (rejecting dropped requests, shortened outputs, tokenizer drift, hidden warmup costs).

- Multi-backend parity: llama.cpp, PyTorch, MLX, and vLLM/SGLang sit behind one BackendAdapter contract so discoveries are never artifacts of a single runtime.

- Negative results and refutations publish with the same visibility and rigor as breakthroughs, building an open scientific record that beats benchmark hype.


- **Owner direction references:** `2026-12-08-lean-model-lab-lean-model-lab-north-star-839751, 2026-12-08-lean-model-lab-lean-model-lab-first-users-06bac1, 2026-12-08-lean-model-lab-lean-model-lab-v1-proof-49c437, 2026-12-08-lean-model-lab-lean-model-lab-out-of-scope-bfc872, 2026-12-08-lean-model-lab-lean-model-lab-ambition-direct-b571c1, 2026-12-08-lean-model-lab-lean-model-lab-ci-runner-and-t-377569`


## 12-Month Quarterly Roadmap & Milestones

### M1: Contributor-Ready Open-Source Foundation (DONE)

- **Quarter / Horizon:** Q1 (Months 1-3, Launch Wave)

- **What a user can do at this stage:** Clone the repository, see the exact 12-month vision and scientific boundaries, run CI-verified model-free checks and tests, and claim a bounded contributor quest on GitHub or Tanduna.

- **What ships:**

  - Public GitHub Actions CI on ubuntu-latest ($0 spend) validating canonical plan lineage, unit tests, and standalone zipapp.

  - Clean AGPL-3.0-only license detection and refreshed README.md, ROADMAP.md, AGENTS.md, CONTRIBUTING.md, PROGRESS.md, and BLOCKERS.md.

  - In-repo Tanduna quests catalog (tanduna/quests.json), schema validator, and matching GitHub quest issues.

- **Observable outcomes:**

  - GitHub Actions CI passes plan self-tests, unit tests, and standalone zipapp verification on pull requests.

  - gh api repos/thepianistdirector/lean-model-lab/license returns AGPL-3.0, and contributor docs accurately distinguish available capabilities from roadmap milestones.

  - 12 well-scoped quests ladder directly to M2-M5 and pass automated schema validation.

### M2: Zero-Friction External v1.0 Quickstart & Reproduction (IN PROGRESS)

- **Quarter / Horizon:** Q1 (Months 1-3)

- **What a user can do at this stage:** Run `lean-model-lab doctor` and a <15s end-to-end model-free smoke test on a fresh clone, inspect the technique catalog as JSON/tables, diff any two exported studies side-by-side, and reproduce a frozen llama.cpp CPU study without hitting setup friction or monitor overhead confounds.

- **What ships:**

  - `lean-model-lab doctor` preflight CLI and `tools/quickstart_smoke.py` end-to-end model-free workflow verifier.

  - Scriptable `--json` and aligned table formatting for `research catalog` and `research mechanisms`.

  - `study-diff` CLI for side-by-side quality, parity, latency, throughput, and full-cost comparisons.

  - Controlled microbenchmark and bounded-overhead improvement for workspace resource monitoring (`resources.py`).

- **Observable outcomes:**

  - A fresh clone completes `doctor` plus `catalog -> propose -> validate -> freeze -> verify -> evaluate` in under 15 seconds in CI.

  - Side-by-side study diffs preserve quality failures, parity mismatches, and explicit UNAVAILABLE markers.

  - At least one external researcher completes an independent v1.0 reproduction with verifiable cost and quality receipts.

### M3: Local-First Model-Training Lab (Small to Any-Size Ladder) (IN PROGRESS)

- **Quarter / Horizon:** Q2 (Months 4-6)

- **What a user can do at this stage:** Define a new neural layer, attention/state-space block, or optimizer rule, run a deterministic pure-Python CPU toy training loop in seconds, scale the exact same recipe to a single-GPU PyTorch/MLX model (1M-150M params), and run paired multi-seed ablations guarded by adversarial anti-gaming training falsifiers.

- **What ships:**

  - Immutable training recipe contract and deterministic stdlib-only reference trainer (`src/lean_model_lab/training.py`) with SGD/AdamW, held-out loss, and explicit nonconvergence reporting.

  - Paired architecture and optimizer ablation harness (`training_ablation.py`) measuring time-to-target-loss and quality-at-fixed-compute across matched seeds.

  - Independent training evaluator and adversarial falsifier suite (`training_evidence.py`) catching data leakage, dropped steps, hidden eval/compile time, and silent NaN recovery.

  - Optional single-GPU PyTorch/MLX training bridge scaling verified toy hypotheses to 1M-150M+ parameter models on commodity hardware.

- **Observable outcomes:**

  - Repeated runs with identical seeds reproduce bit-for-bit loss curves on CPU and deterministic bounded variance on single GPU.

  - At least 3 paired architecture/optimizer ablation studies (including at least one falsified/negative mechanism) publish complete raw step ledgers and wall-time accounting.

  - All adversarial training defect fixtures fail validation with specific ContractError diagnostics.

### M4: Universal Multi-Backend Inference & Serving Foundry (PLANNED)

- **Quarter / Horizon:** Q3 (Months 7-9)

- **What a user can do at this stage:** Run the same frozen inference or serving comparison across llama.cpp, PyTorch, MLX, and vLLM/SGLang on local CPU or single GPU—evaluating quantization, speculative decoding, KV-cache eviction/compression, and adaptive routing with true tail latency, memory, and sensor-measured energy.

- **What ships:**

  - Pluggable `BackendAdapter` protocol (`backend.py`) decoupling `runner` from `llama_adapter.py`, plus a clearly labeled `TEST_ONLY_MOCK` contract backend.

  - Optional cleanly gated local adapters for PyTorch (CPU/single-GPU), MLX (Apple Silicon), and vLLM/SGLang while keeping the core package stdlib-only.

  - Online serving load-sweep harness (paced/burst/queue contention/batch fragmentation) and sensor-bounded energy measurement adapters (RAPL/NVML, never TDP estimates).

- **Observable outcomes:**

  - Identical frozen recipes execute across at least 3 distinct local runtimes with verified tokenizer/output parity and full-cost reconciliation.

  - At least 2 cross-backend quantization/speculation/KV-cache studies expose workloads where each optimization helps and where it regresses.

  - Missing energy sensors remain explicitly UNAVAILABLE; measured runs carry raw sensor provenance and uncertainty.

### M5: Autonomous Research Loop & Community Frontier Discoveries (BLOCKED ON M1-M4 + OWNER APPROVAL)

- **Quarter / Horizon:** Q4 (Months 10-12)

- **What a user can do at this stage:** Point Lean Model Lab at a bottleneck hypothesis, let it cross-check 50+ cataloged techniques and composition hazards, synthesize falsifiers and ablations, execute bounded local training or inference confirmation, and export a self-contained offline discovery manuscript + workbench that any independent researcher can verify in one command.

- **What ships:**

  - Expanded source-backed catalog covering 50+ training and inference technique families with explicit composition hazard rules and applicability envelopes.

  - Automated hypothesis-to-falsifier-to-ablation research workflow compiling reproducible offline manuscripts and interactive HTML workbenches.

  - Owner-authorized public v1.0+ release artifacts and native Tanduna roadmap/quests publication.

- **Observable outcomes:**

  - At least 10 frozen training and inference studies independently reproduced by external researchers on commodity hardware with raw receipts.

  - At least 1 independently confirmed community mechanism beats the strongest known baseline combination by >=2x efficiency at matched quality or statistically significant held-out quality gain at fixed compute budget.

  - Public release and native Tanduna publication completed with explicit owner authorization.


## Detailed Historical Wave Ledger

Build Lean Model Lab v1.0 as an externally usable research platform for ambitious model-efficiency mechanisms, and produce three reproducible quality-and-cost findings, including a substantive new-mechanism investigation.


249 active task outcomes; 32 waves; 472 explicit prerequisite edges.

The original 27 task records, 71 edges, original Waves 0–8 and eight scientific gates are preserved verbatim in [historical roadmap](plan/lineage/821c6364/ROADMAP.md). The new narrow inference path does not mark training or analytical predecessors complete.

## Evidence and scope

- **observed fact**: The immutable source snapshot has 27 tasks and 71 structured dependency edges; LM-F01..F03 are three accepted DONE documentation/tooling outcomes.

- **source requirement**: Owner launch requires actual inference, quality, full accounting, recovery, public external reproduction and native Tanduna publication.

- **proposal**: The September 7 expansion retains 216 outcomes grounded in the source programme. Sixteen bounded successors now target local 0.2 and 0.4; the eight existing serving outcomes target 0.3 with acceptance, dependencies and evidence unchanged. These local milestones do not complete the public 0.1 gates.

- **assumption**: Future and exploratory task packets remain deferred unless explicitly admitted. The September 8 local continuation has exact resource bounds; target versions alone establish no execution, quality, participant or publication evidence.

- **unresolved decision**: The reviewed Qwen2.5-14B-Instruct FP16 profile is selected within the owner-authorized model change. Local 0.4 work is authorized; public publication, qualified human review and fresh external reproduction remain unresolved separate gates.

- **observed fact**: The frozen 0.1 candidate is retained at .cache/release-review-20260908-03; its allocation is CLOSED. No version change rewrites its failed quality/parity or original evidence.

- **owner authorization**: September 8 local continuation: 60,000,000,000 aggregate RAM bytes, at most 12 inference compute threads, 200,000,000,000 project disk bytes, one heavy job and 43,200 seconds from monotonic 267268865220540 to deadline 310468865220540; no automatic reset or publication permission.

- **scope decision**: docs/decisions/0.4-scope.md defines the three local contracts, bounded source-successor mappings, ownership, falsifiers and remaining public/human/external gates. New task waves are additive; long-term predecessor requirements are not removed.

- **owner mission**: Lucas Santana, 2026-09-08: discover transformative inference AND training mechanisms; known cache optimization is an infrastructure control, not the research destination. docs/RESEARCH-MISSION.md governs current priorities.

- **current priority**: Wave 30 adds eight PLANNED / NOT TESTED local 0.4 outcomes for an inert research catalog/proposal/control plane. A catalog entry cannot enable an adapter; compose reports applicability and risks, and compile supports only the exact registered prefix-cache control via the existing v2 recipe.

- **owner execution disposition**: The in-flight main 14B recipe continues unchanged as a known-method infrastructure control. Only the frozen but unstarted long paced and burst measurement runs are DEFERRED by owner-directed reprioritization. Their definitions/hashes remain retained; no hidden shortening or executed-study claim. Existing serving implementation/test/runtime evidence and all wave acceptance stay intact.

- **research contract**: Proposals distinguish efficiency-at-quality from quality-at-budget, bind closest prior art and technical delta, strong applicable baselines/combinations, ablations, adversarial falsifiers, independently versioned quality evaluation, uncertainty/effect rules, development/confirmation boundaries and complete costs. Training scopes and inference scopes remain distinct.

- **evidence boundary**: An immutable research freeze includes the source catalog bytes and proposal/experiment contract. Schema validity, readiness and registered-control compilation are model-free software results, not execution admission, LLM quality, a measured frontier, human review or novelty certification.

- **retained superseded pre-v1 research scope**: Historical scope before the owner v1 reconciliation: Wave 31 adds six next later-0.x experimental outcomes with focused prerequisites for cheap falsification, independently useful bounded local inference/training prototypes, programme frontier, local scaling and protected confirmation. Per-experiment reference controls, complete costs, lawful data, numerical correctness, finite resource limits, isolation before untrusted execution and frozen quality remain mandatory. All accepted/source task objects and existing prerequisite chains remain unchanged; no unrelated full catalog or remote orchestration is required before a local prototype.

- **current owner v1 dispatch**: tanduna-v1-research-20260908-lean-model-lab supersedes the 0.4 endpoint. Reconciled once into the existing project/native goal by root; fourteen previously unstarted Wave 30/31 task definitions are preserved as superseded scope. Current v1 acceptance is unmet. The full owner instruction is recorded by root in docs/V1-CONTRACT.md and STATUS.md.

- **bounded v1 local verification**: Original research matrices, separate three-cell reproduction, clean same-host package/recovery and actual offline artifact browser checks have scoped local evidence. Exact source/CLI/research delivery and public drafts are prepared; overall v1 public/external/human acceptance remains incomplete.


## Wave 0: Accepted architecture and planning foundation

- Horizon: foundation.

- Outcome: Preserve three accepted documentation/tooling outcomes without claiming runtime delivery.

- Entry dependencies: none.

- Exit evidence: Accepted root review and plan-tool checks in immutable foundation STATUS.md.

- Assigned tasks (3): LM-F01, LM-F02, LM-F03.

  - LM-F01: Establish the architecture and experiment contract — DONE / DONE.

  - LM-F02: Establish the outcome and dependency roadmap — DONE / DONE.

  - LM-F03: Establish an executable next-work packet and repository-plan validation — DONE / DONE.


## Wave 1: A lawful workload has a frozen quality contract

- Horizon: 0.1.

- Outcome: Bind model, tokenizer, trace, hardware, runtime, quality plan and finite paired schedule; reject unresolved mandatory fields before compute.

- Entry dependencies: LM-F03.

- Exit evidence: Bind model, tokenizer, trace, hardware, runtime, quality plan and finite paired schedule; reject unresolved mandatory fields before compute.

- Assigned tasks (8): LM-W01-T01, LM-W01-T02, LM-W01-T03, LM-W01-T04, LM-W01-T05, LM-W01-T06, LM-W01-T07, LM-W01-T08.

  - LM-W01-T01: Pin model rights and exact artifacts — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W01-T02: Bind tokenizer and text semantics — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W01-T03: Admit one CPU backend — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W01-T04: Bound the shared-host experiment — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W01-T05: Freeze the 128-request workload — IN PROGRESS / AUTOMATED PASS.

  - LM-W01-T06: Predeclare a real quality rule — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W01-T07: Freeze one policy and interpretation threshold — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W01-T08: Approve the immutable comparison manifest — IN PROGRESS / RUNTIME VERIFIED.


## Wave 2: Model-free checks reject invalid evidence

- Horizon: 0.1.

- Outcome: A documented model-free command runs representative defect fixtures and exits nonzero for each invalid family; zero-test success cannot pass.

- Entry dependencies: LM-W01-T08.

- Exit evidence: A documented model-free command runs representative defect fixtures and exits nonzero for each invalid family; zero-test success cannot pass.

- Assigned tasks (8): LM-W02-T01, LM-W02-T02, LM-W02-T03, LM-W02-T04, LM-W02-T05, LM-W02-T06, LM-W02-T07, LM-W02-T08.

  - LM-W02-T01: Validate versioned comparison records — IN PROGRESS / AUTOMATED PASS.

  - LM-W02-T02: Reproduce the synthetic request trace — IN PROGRESS / AUTOMATED PASS.

  - LM-W02-T03: Validate identity and quality mutations — IN PROGRESS / AUTOMATED PASS.

  - LM-W02-T04: Validate timing units and event order — IN PROGRESS / AUTOMATED PASS.

  - LM-W02-T05: Reconcile the full request population — IN PROGRESS / AUTOMATED PASS.

  - LM-W02-T06: Represent unavailable telemetry explicitly — IN PROGRESS / AUTOMATED PASS.

  - LM-W02-T07: Validate attempt and artifact identities — IN PROGRESS / AUTOMATED PASS.

  - LM-W02-T08: Prove falsifier discovery in the CLI — IN PROGRESS / AUTOMATED PASS.


## Wave 3: One CPU backend executes both comparison arms

- Horizon: 0.1.

- Outcome: Real baseline/candidate artifacts pass identity, arrival, stop-rule and completeness checks; unsupported timing remains unavailable.

- Entry dependencies: LM-W01-T08, LM-W02-T08.

- Exit evidence: Real baseline/candidate artifacts pass identity, arrival, stop-rule and completeness checks; unsupported timing remains unavailable.

- Assigned tasks (8): LM-W03-T01, LM-W03-T02, LM-W03-T03, LM-W03-T04, LM-W03-T05, LM-W03-T06, LM-W03-T07, LM-W03-T08.

  - LM-W03-T01: Probe the admitted backend locally — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W03-T02: Load reviewed local model artifacts — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W03-T03: Capture actual request lifecycle events — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W03-T04: Execute the baseline under both concurrency modes — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W03-T05: Implement the single declared policy arm — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W03-T06: Account for cold and warm preparation — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W03-T07: Interrupt and recover a real attempt — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W03-T08: Demonstrate backend parity of contracts — IN PROGRESS / RUNTIME VERIFIED.


## Wave 4: Full costs and quality constrain measured findings

- Horizon: 0.1.

- Outcome: The conclusion follows frozen eligibility/practical thresholds and measured uncertainty; quality failure or noise cannot become a positive claim.

- Entry dependencies: LM-W02-T08, LM-W03-T08.

- Exit evidence: The conclusion follows frozen eligibility/practical thresholds and measured uncertainty; quality failure or noise cannot become a positive claim.

- Assigned tasks (8): LM-W04-T01, LM-W04-T02, LM-W04-T03, LM-W04-T04, LM-W04-T05, LM-W04-T06, LM-W04-T07, LM-W04-T08.

  - LM-W04-T01: Evaluate actual outputs against the frozen rule — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W04-T02: Aggregate latency from observable events — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W04-T03: Compute throughput with complete denominators — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W04-T04: Execute counterbalanced repeated pairs — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W04-T05: Report small-sample uncertainty and tails — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W04-T06: Reconcile full-wall resource accounting — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W04-T07: Regenerate an accessible evidence report — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W04-T08: Record a scoped gain, null or regression finding — IN PROGRESS / RUNTIME VERIFIED.


## Wave 5: External researchers can reproduce the public finding

- Horizon: 0.1.

- Outcome: Publish approved waves/tasks/dependencies via supported review workflow and read back counts, IDs, release status and actual access instructions.

- Entry dependencies: LM-W04-T08.

- Exit evidence: Publish approved waves/tasks/dependencies via supported review workflow and read back counts, IDs, release status and actual access instructions.

- Assigned tasks (8): LM-W05-T01, LM-W05-T02, LM-W05-T03, LM-W05-T04, LM-W05-T05, LM-W05-T06, LM-W05-T07, LM-W05-T08.

  - LM-W05-T01: Package the runnable local tool — IN PROGRESS / AUTOMATED PASS.

  - LM-W05-T02: Document lawful first-run retrieval — IN PROGRESS / AUTOMATED PASS.

  - LM-W05-T03: Test a clean packaged execution and recovery — IN PROGRESS / AUTOMATED PASS.

  - LM-W05-T04: Review first-run and report accessibility — PLANNED / NOT TESTED.

  - LM-W05-T05: Prepare the rights-complete release candidate — IN PROGRESS / AUTOMATED PASS.

  - LM-W05-T06: Publish and read back the authorized version — PLANNED / NOT TESTED.

  - LM-W05-T07: Verify the external researcher workflow — PLANNED / NOT TESTED.

  - LM-W05-T08: Publish and verify the native Tanduna programme — PLANNED / NOT TESTED.


## Wave 6: Arrival and service semantics stay comparable

- Horizon: 0.3.

- Outcome: A report contrasts offline and online scopes using matched traces and explains where throughput conclusions fail to transfer.

- Entry dependencies: LM-W04-T08.

- Exit evidence: A report contrasts offline and online scopes using matched traces and explains where throughput conclusions fail to transfer. Owner execution disposition, 2026-09-08: unstarted long paced/burst measurements are DEFERRED with frozen definitions retained. Existing implementation/tests remain evidenced; the full serving acceptance is still open.

- Assigned tasks (8): LM-W06-T01, LM-W06-T02, LM-W06-T03, LM-W06-T04, LM-W06-T05, LM-W06-T06, LM-W06-T07, LM-W06-T08.

  - LM-W06-T01: Define offered and achieved load separately — IN PROGRESS / AUTOMATED PASS.

  - LM-W06-T02: Support reproducible nonuniform arrivals — IN PROGRESS / AUTOMATED PASS.

  - LM-W06-T03: Separate client and engine queue intervals — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W06-T04: Resolve prefill and decode phases — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W06-T05: Measure streamed inter-token behavior — IN PROGRESS / AUTOMATED PASS.

  - LM-W06-T06: Score SLO-qualified goodput — IN PROGRESS / AUTOMATED PASS.

  - LM-W06-T07: Expose saturation and overload failures — IN PROGRESS / AUTOMATED PASS.

  - LM-W06-T08: Publish a serving-semantics comparison — IN PROGRESS / IMPLEMENTED.


## Wave 7: Cache and batching policies expose their true costs

- Horizon: later 0.x.

- Outcome: Compare valid policies by quality, memory, full cost and latency strata, retaining workloads where each policy regresses.

- Entry dependencies: LM-W06-T08.

- Exit evidence: Compare valid policies by quality, memory, full cost and latency strata, retaining workloads where each policy regresses.

- Assigned tasks (8): LM-W07-T01, LM-W07-T02, LM-W07-T03, LM-W07-T04, LM-W07-T05, LM-W07-T06, LM-W07-T07, LM-W07-T08.

  - LM-W07-T01: Define cache ownership and lifecycle — PLANNED / NOT TESTED.

  - LM-W07-T02: Measure cache preparation amortization — PLANNED / NOT TESTED.

  - LM-W07-T03: Compare eviction under memory pressure — PLANNED / NOT TESTED.

  - LM-W07-T04: Quantify cache contention at concurrent admission — PLANNED / NOT TESTED.

  - LM-W07-T05: Compare static and dynamic batching contracts — PLANNED / NOT TESTED.

  - LM-W07-T06: Measure padding and batch fragmentation — PLANNED / NOT TESTED.

  - LM-W07-T07: Test cache cancellation and retry integrity — PLANNED / NOT TESTED.

  - LM-W07-T08: Publish policy applicability boundaries — PLANNED / NOT TESTED.


## Wave 8: Training starts with a reproducible baseline

- Horizon: later 0.x.

- Outcome: Held-out loss, time-to-quality and seed variation regenerate from raw records; nonconvergence remains visible.

- Entry dependencies: LM-W02-T08, LM-W04-T08.

- Exit evidence: Held-out loss, time-to-quality and seed variation regenerate from raw records; nonconvergence remains visible.

- Assigned tasks (8): LM-W08-T01, LM-W08-T02, LM-W08-T03, LM-W08-T04, LM-W08-T05, LM-W08-T06, LM-W08-T07, LM-W08-T08.

  - LM-W08-T01: Freeze lawful training and held-out data — PLANNED / NOT TESTED.

  - LM-W08-T02: Define exposure and token accounting — PLANNED / NOT TESTED.

  - LM-W08-T03: Pin initialization and seed schedule — PLANNED / NOT TESTED.

  - LM-W08-T04: Freeze optimizer and data order — PLANNED / NOT TESTED.

  - LM-W08-T05: Define held-out target and evaluation cadence — PLANNED / NOT TESTED.

  - LM-W08-T06: Execute a bounded tiny training control — PLANNED / NOT TESTED.

  - LM-W08-T07: Recover training without exposure ambiguity — PLANNED / NOT TESTED.

  - LM-W08-T08: Publish baseline convergence evidence — PLANNED / NOT TESTED.


## Wave 9: Analytical models disclose their calibrated limits

- Horizon: later 0.x.

- Outcome: Every simulated result references a model version and calibration envelope with separate measured evidence and invalid extrapolation labels.

- Entry dependencies: LM-W04-T08, LM-W08-T08.

- Exit evidence: Every simulated result references a model version and calibration envelope with separate measured evidence and invalid extrapolation labels.

- Assigned tasks (8): LM-W09-T01, LM-W09-T02, LM-W09-T03, LM-W09-T04, LM-W09-T05, LM-W09-T06, LM-W09-T07, LM-W09-T08.

  - LM-W09-T01: Version analytical model assumptions — PLANNED / NOT TESTED.

  - LM-W09-T02: Separate calibration and test evidence — PLANNED / NOT TESTED.

  - LM-W09-T03: Calibrate a compute and bandwidth ceiling — PLANNED / NOT TESTED.

  - LM-W09-T04: Model memory capacity and cache demand — PLANNED / NOT TESTED.

  - LM-W09-T05: Calibrate a request queue model — PLANNED / NOT TESTED.

  - LM-W09-T06: Quantify held-out prediction error — PLANNED / NOT TESTED.

  - LM-W09-T07: Propagate parameter uncertainty — PLANNED / NOT TESTED.

  - LM-W09-T08: Publish simulation-to-measurement correspondence — PLANNED / NOT TESTED.


## Wave 10: Packing and checkpointing preserve time to quality

- Horizon: later 0.x.

- Outcome: A report identifies lengths, batches and memory limits where each technique helps or regresses with exact supporting evidence.

- Entry dependencies: LM-W08-T08, LM-W09-T08.

- Exit evidence: A report identifies lengths, batches and memory limits where each technique helps or regresses with exact supporting evidence.

- Assigned tasks (8): LM-W10-T01, LM-W10-T02, LM-W10-T03, LM-W10-T04, LM-W10-T05, LM-W10-T06, LM-W10-T07, LM-W10-T08.

  - LM-W10-T01: Freeze equivalent training comparisons — PLANNED / NOT TESTED.

  - LM-W10-T02: Implement sequence packing with semantic masks — PLANNED / NOT TESTED.

  - LM-W10-T03: Measure packing preparation and waste — PLANNED / NOT TESTED.

  - LM-W10-T04: Validate checkpoint recomputation correctness — PLANNED / NOT TESTED.

  - LM-W10-T05: Measure checkpoint memory/time tradeoffs — PLANNED / NOT TESTED.

  - LM-W10-T06: Test interactions with accumulation and RNG — PLANNED / NOT TESTED.

  - LM-W10-T07: Evaluate paired time-to-quality outcomes — PLANNED / NOT TESTED.

  - LM-W10-T08: Publish training efficiency failure boundaries — PLANNED / NOT TESTED.


## Wave 11: Evaluator immutability survives adversarial controls

- Horizon: later 0.x.

- Outcome: Version representative gaming/failure fixtures with expected evaluator decisions and demonstrated defect detection coverage.

- Entry dependencies: LM-W04-T08, LM-W10-T08.

- Exit evidence: Version representative gaming/failure fixtures with expected evaluator decisions and demonstrated defect detection coverage.

- Assigned tasks (8): LM-W11-T01, LM-W11-T02, LM-W11-T03, LM-W11-T04, LM-W11-T05, LM-W11-T06, LM-W11-T07, LM-W11-T08.

  - LM-W11-T01: Authenticate complete comparison provenance — PLANNED / NOT TESTED.

  - LM-W11-T02: Detect tokenizer and template substitutions — PLANNED / NOT TESTED.

  - LM-W11-T03: Detect truncated and selectively omitted outputs — PLANNED / NOT TESTED.

  - LM-W11-T04: Protect frozen quality thresholds — PLANNED / NOT TESTED.

  - LM-W11-T05: Separate candidate and evaluator capabilities — PLANNED / NOT TESTED.

  - LM-W11-T06: Validate training data and loss-mask integrity — PLANNED / NOT TESTED.

  - LM-W11-T07: Quarantine invalid imported evidence — PLANNED / NOT TESTED.

  - LM-W11-T08: Publish an integrity regression corpus — PLANNED / NOT TESTED.


## Wave 12: Variance and tails determine conclusions

- Horizon: later 0.x.

- Outcome: Independent recomputation reproduces intervals and decision labels, including null findings and disagreement among supported estimands.

- Entry dependencies: LM-W06-T08, LM-W10-T08, LM-W11-T08.

- Exit evidence: Independent recomputation reproduces intervals and decision labels, including null findings and disagreement among supported estimands.

- Assigned tasks (8): LM-W12-T01, LM-W12-T02, LM-W12-T03, LM-W12-T04, LM-W12-T05, LM-W12-T06, LM-W12-T07, LM-W12-T08.

  - LM-W12-T01: Freeze estimands and experimental units — PLANNED / NOT TESTED.

  - LM-W12-T02: Balance order and cache carryover — PLANNED / NOT TESTED.

  - LM-W12-T03: Predeclare missingness and outlier treatment — PLANNED / NOT TESTED.

  - LM-W12-T04: Estimate paired effects robustly — PLANNED / NOT TESTED.

  - LM-W12-T05: Quantify tail resolution and instability — PLANNED / NOT TESTED.

  - LM-W12-T06: Control repeated and multiple comparisons — PLANNED / NOT TESTED.

  - LM-W12-T07: Diagnose thermal/load-driven variation — PLANNED / NOT TESTED.

  - LM-W12-T08: Publish statistical limitations with findings — PLANNED / NOT TESTED.


## Wave 13: Untouched workloads govern confirmation

- Horizon: later 0.x.

- Outcome: Publish access counts, controls, quality decision and applicability without exposing protected/private inputs or claiming universal transfer.

- Entry dependencies: LM-W11-T08, LM-W12-T08.

- Exit evidence: Publish access counts, controls, quality decision and applicability without exposing protected/private inputs or claiming universal transfer.

- Assigned tasks (8): LM-W13-T01, LM-W13-T02, LM-W13-T03, LM-W13-T04, LM-W13-T05, LM-W13-T06, LM-W13-T07, LM-W13-T08.

  - LM-W13-T01: Define search and confirmation partitions — PLANNED / NOT TESTED.

  - LM-W13-T02: Enforce protected confirmation execution — PLANNED / NOT TESTED.

  - LM-W13-T03: Reserve a finite confirmation budget — PLANNED / NOT TESTED.

  - LM-W13-T04: Lock candidate and selection rules — PLANNED / NOT TESTED.

  - LM-W13-T05: Control checkpoint confirmation access — PLANNED / NOT TESTED.

  - LM-W13-T06: Run untouched workload confirmation — PLANNED / NOT TESTED.

  - LM-W13-T07: Handle confirmation leakage or compromise — PLANNED / NOT TESTED.

  - LM-W13-T08: Release scoped confirmation findings — PLANNED / NOT TESTED.


## Wave 14: Hardware observations have explicit provenance

- Horizon: later 0.x.

- Outcome: Each supported environment has actual probe evidence and limitations rather than upstream capability claims masquerading as qualification.

- Entry dependencies: LM-W04-T08.

- Exit evidence: Each supported environment has actual probe evidence and limitations rather than upstream capability claims masquerading as qualification.

- Assigned tasks (8): LM-W14-T01, LM-W14-T02, LM-W14-T03, LM-W14-T04, LM-W14-T05, LM-W14-T06, LM-W14-T07, LM-W14-T08.

  - LM-W14-T01: Inventory stable device and runtime identity — PLANNED / NOT TESTED.

  - LM-W14-T02: Calibrate timer resolution and overhead — PLANNED / NOT TESTED.

  - LM-W14-T03: Verify asynchronous synchronization boundaries — PLANNED / NOT TESTED.

  - LM-W14-T04: Record concurrent host pressure — PLANNED / NOT TESTED.

  - LM-W14-T05: Record thermal and clock capabilities — PLANNED / NOT TESTED.

  - LM-W14-T06: Measure scoped peak memory — PLANNED / NOT TESTED.

  - LM-W14-T07: Validate probe failure and permissions — PLANNED / NOT TESTED.

  - LM-W14-T08: Publish measurement capability matrices — PLANNED / NOT TESTED.


## Wave 15: Energy is measured inside a known boundary

- Horizon: long-term.

- Outcome: Raw sensor evidence, method, uncertainty and boundary accompany findings; TDP-based estimates cannot enter the measured-energy column.

- Entry dependencies: LM-W14-T08.

- Exit evidence: Raw sensor evidence, method, uncertainty and boundary accompany findings; TDP-based estimates cannot enter the measured-energy column.

- Assigned tasks (8): LM-W15-T01, LM-W15-T02, LM-W15-T03, LM-W15-T04, LM-W15-T05, LM-W15-T06, LM-W15-T07, LM-W15-T08.

  - LM-W15-T01: Admit a sensor with documented scope — PLANNED / NOT TESTED.

  - LM-W15-T02: Validate counter rollover and resets — PLANNED / NOT TESTED.

  - LM-W15-T03: Synchronize sampling with run envelopes — PLANNED / NOT TESTED.

  - LM-W15-T04: Integrate sampled power with missingness — PLANNED / NOT TESTED.

  - LM-W15-T05: Separate host and accelerator energy — PLANNED / NOT TESTED.

  - LM-W15-T06: Measure idle and instrumentation effects — PLANNED / NOT TESTED.

  - LM-W15-T07: Compare energy at fixed quality and work — PLANNED / NOT TESTED.

  - LM-W15-T08: Publish sensor-qualified energy findings — PLANNED / NOT TESTED.


## Wave 16: Quantization and speculation preserve declared quality

- Horizon: long-term.

- Outcome: Independent confirmation reports quality/time/memory tradeoffs and cases where conversion or drafting eliminates any apparent benefit.

- Entry dependencies: LM-W07-T08, LM-W11-T08, LM-W12-T08, LM-W13-T08.

- Exit evidence: Independent confirmation reports quality/time/memory tradeoffs and cases where conversion or drafting eliminates any apparent benefit.

- Assigned tasks (8): LM-W16-T01, LM-W16-T02, LM-W16-T03, LM-W16-T04, LM-W16-T05, LM-W16-T06, LM-W16-T07, LM-W16-T08.

  - LM-W16-T01: Freeze quantization comparison semantics — PLANNED / NOT TESTED.

  - LM-W16-T02: Review quantized artifacts and conversion rights — PLANNED / NOT TESTED.

  - LM-W16-T03: Measure conversion and calibration overhead — PLANNED / NOT TESTED.

  - LM-W16-T04: Evaluate quantized quality by workload stratum — PLANNED / NOT TESTED.

  - LM-W16-T05: Define speculative decoding equivalence claims — PLANNED / NOT TESTED.

  - LM-W16-T06: Account rejected speculation and draft costs — PLANNED / NOT TESTED.

  - LM-W16-T07: Stress speculation under variable acceptance — PLANNED / NOT TESTED.

  - LM-W16-T08: Publish advanced-inference applicability findings — PLANNED / NOT TESTED.


## Wave 17: Precision and kernels pass numerical checks

- Horizon: long-term.

- Outcome: Report only tested shapes, dtypes and devices with overhead-inclusive results and explicit failure boundaries.

- Entry dependencies: LM-W10-T08, LM-W11-T08, LM-W12-T08, LM-W13-T08.

- Exit evidence: Report only tested shapes, dtypes and devices with overhead-inclusive results and explicit failure boundaries.

- Assigned tasks (8): LM-W17-T01, LM-W17-T02, LM-W17-T03, LM-W17-T04, LM-W17-T05, LM-W17-T06, LM-W17-T07, LM-W17-T08.

  - LM-W17-T01: Specify numerical reference and tolerance — PLANNED / NOT TESTED.

  - LM-W17-T02: Review bounded kernel execution admission — PLANNED / NOT TESTED.

  - LM-W17-T03: Test forward values on difficult inputs — PLANNED / NOT TESTED.

  - LM-W17-T04: Test gradients against trusted controls — PLANNED / NOT TESTED.

  - LM-W17-T05: Detect precision and accumulation changes — PLANNED / NOT TESTED.

  - LM-W17-T06: Measure compilation and shape specialization — PLANNED / NOT TESTED.

  - LM-W17-T07: Evaluate numerical stability through training — PLANNED / NOT TESTED.

  - LM-W17-T08: Publish kernel speed and correctness envelopes — PLANNED / NOT TESTED.


## Wave 18: Optimizer comparisons preserve convergence fairness

- Horizon: long-term.

- Outcome: Report data/model/precision-specific convergence and cost effects with null and adverse results and exact tuning effort.

- Entry dependencies: LM-W08-T08, LM-W10-T08, LM-W12-T08, LM-W13-T08.

- Exit evidence: Report data/model/precision-specific convergence and cost effects with null and adverse results and exact tuning effort.

- Assigned tasks (8): LM-W18-T01, LM-W18-T02, LM-W18-T03, LM-W18-T04, LM-W18-T05, LM-W18-T06, LM-W18-T07, LM-W18-T08.

  - LM-W18-T01: Freeze optimizer comparison budgets — PLANNED / NOT TESTED.

  - LM-W18-T02: Preserve batch exposure and data order — PLANNED / NOT TESTED.

  - LM-W18-T03: Record optimizer state and memory overhead — PLANNED / NOT TESTED.

  - LM-W18-T04: Define equal tuning allocations — PLANNED / NOT TESTED.

  - LM-W18-T05: Validate update numerics and recovery — PLANNED / NOT TESTED.

  - LM-W18-T06: Measure full time to quality across seeds — PLANNED / NOT TESTED.

  - LM-W18-T07: Confirm selected optimizer settings untouched — PLANNED / NOT TESTED.

  - LM-W18-T08: Publish optimizer applicability boundaries — PLANNED / NOT TESTED.


## Wave 19: Distributed models account for communication

- Horizon: long-term.

- Outcome: Per-topology evidence compares predictions and authorized runs with uncertainty and no pooled superiority claim.

- Entry dependencies: LM-W09-T08, LM-W11-T08, LM-W14-T08.

- Exit evidence: Per-topology evidence compares predictions and authorized runs with uncertainty and no pooled superiority claim.

- Assigned tasks (8): LM-W19-T01, LM-W19-T02, LM-W19-T03, LM-W19-T04, LM-W19-T05, LM-W19-T06, LM-W19-T07, LM-W19-T08.

  - LM-W19-T01: Define simulated distributed topology — PLANNED / NOT TESTED.

  - LM-W19-T02: Model collective communication costs — PLANNED / NOT TESTED.

  - LM-W19-T03: Model memory partition and replication — PLANNED / NOT TESTED.

  - LM-W19-T04: Represent stragglers and synchronization — PLANNED / NOT TESTED.

  - LM-W19-T05: Review real distributed resource admission — PLANNED / NOT TESTED.

  - LM-W19-T06: Measure approved communication and compute overlap — PLANNED / NOT TESTED.

  - LM-W19-T07: Reconcile distributed failures and partial work — PLANNED / NOT TESTED.

  - LM-W19-T08: Publish separate simulation and hardware findings — PLANNED / NOT TESTED.


## Wave 20: Profiler evidence motivates falsifiable hypotheses

- Horizon: long-term.

- Outcome: A searchable record links predictions, experiments and contrary evidence; unsupported causal explanations remain explicitly speculative.

- Entry dependencies: LM-W16-T08, LM-W17-T08, LM-W19-T08.

- Exit evidence: A searchable record links predictions, experiments and contrary evidence; unsupported causal explanations remain explicitly speculative.

- Assigned tasks (8): LM-W20-T01, LM-W20-T02, LM-W20-T03, LM-W20-T04, LM-W20-T05, LM-W20-T06, LM-W20-T07, LM-W20-T08.

  - LM-W20-T01: Admit a bounded diagnostic profile — PLANNED / NOT TESTED.

  - LM-W20-T02: Attribute observed bottlenecks to phases — PLANNED / NOT TESTED.

  - LM-W20-T03: Measure profiler perturbation — PLANNED / NOT TESTED.

  - LM-W20-T04: Produce a single-change hypothesis contract — PLANNED / NOT TESTED.

  - LM-W20-T05: Check analytical plausibility of predicted effects — PLANNED / NOT TESTED.

  - LM-W20-T06: Review hypothesis permissions and resource needs — PLANNED / NOT TESTED.

  - LM-W20-T07: Prioritize diagnostic experiments by information — PLANNED / NOT TESTED.

  - LM-W20-T08: Record supported and refuted hypotheses — PLANNED / NOT TESTED.


## Wave 21: Search methods share equal experiment budgets

- Horizon: exploratory.

- Outcome: Compare fixed/agent search under the frozen budget and publish no-benefit or failure findings without treating exploratory scope as promised delivery.

- Entry dependencies: LM-W13-T08, LM-W20-T08.

- Exit evidence: Compare fixed/agent search under the frozen budget and publish no-benefit or failure findings without treating exploratory scope as promised delivery.

- Assigned tasks (8): LM-W21-T01, LM-W21-T02, LM-W21-T03, LM-W21-T04, LM-W21-T05, LM-W21-T06, LM-W21-T07, LM-W21-T08.

  - LM-W21-T01: Specify fixed and agent-guided search arms — PLANNED / NOT TESTED.

  - LM-W21-T02: Enforce a shared budget ledger — PLANNED / NOT TESTED.

  - LM-W21-T03: Isolate search execution and evaluator authority — PLANNED / NOT TESTED.

  - LM-W21-T04: Record complete proposal and trial history — PLANNED / NOT TESTED.

  - LM-W21-T05: Separate search randomness from benchmark noise — PLANNED / NOT TESTED.

  - LM-W21-T06: Compute constrained Pareto sets honestly — PLANNED / NOT TESTED.

  - LM-W21-T07: Confirm locked search selections — PLANNED / NOT TESTED.

  - LM-W21-T08: Decide whether agent guidance earns continued scope — PLANNED / NOT TESTED.


## Wave 22: Recipes survive independent confirmation

- Horizon: long-term.

- Outcome: Package exact settings and contrary evidence with scope-specific confirmation status and actionable reproduction instructions.

- Entry dependencies: LM-W13-T08, LM-W16-T08, LM-W18-T08.

- Exit evidence: Package exact settings and contrary evidence with scope-specific confirmation status and actionable reproduction instructions.

- Assigned tasks (8): LM-W22-T01, LM-W22-T02, LM-W22-T03, LM-W22-T04, LM-W22-T05, LM-W22-T06, LM-W22-T07, LM-W22-T08.

  - LM-W22-T01: Define a recipe applicability envelope — PLANNED / NOT TESTED.

  - LM-W22-T02: Select recipes without confirmation feedback — PLANNED / NOT TESTED.

  - LM-W22-T03: Lock recipe configuration and artifact digests — PLANNED / NOT TESTED.

  - LM-W22-T04: Repeat confirmation in a fresh process — PLANNED / NOT TESTED.

  - LM-W22-T05: Ablate interactions in combined recipes — PLANNED / NOT TESTED.

  - LM-W22-T06: Test boundary workloads and resource exhaustion — PLANNED / NOT TESTED.

  - LM-W22-T07: Have an independent reviewer assess robustness — PLANNED / NOT TESTED.

  - LM-W22-T08: Publish recipes including non-transferring outcomes — PLANNED / NOT TESTED.


## Wave 23: Researchers inspect tradeoffs accessibly

- Horizon: long-term.

- Outcome: Real participants can explain eligibility, limitations and reproduction path; record observed confusion and fixes independently of click tests.

- Entry dependencies: LM-W12-T08, LM-W22-T08.

- Exit evidence: Real participants can explain eligibility, limitations and reproduction path; record observed confusion and fixes independently of click tests.

- Assigned tasks (8): LM-W23-T01, LM-W23-T02, LM-W23-T03, LM-W23-T04, LM-W23-T05, LM-W23-T06, LM-W23-T07, LM-W23-T08.

  - LM-W23-T01: Design read-only comparison navigation — PLANNED / NOT TESTED.

  - LM-W23-T02: Present quality before performance eligibility — PLANNED / NOT TESTED.

  - LM-W23-T03: Compare complete metric vectors — PLANNED / NOT TESTED.

  - LM-W23-T04: Trace rendered values back to artifacts — PLANNED / NOT TESTED.

  - LM-W23-T05: Separate simulated, estimated and measured views — PLANNED / NOT TESTED.

  - LM-W23-T06: Support keyboard and narrow-screen inspection — PLANNED / NOT TESTED.

  - LM-W23-T07: Inspect uncertainty and device-specific tradeoffs — PLANNED / NOT TESTED.

  - LM-W23-T08: Validate the researcher interpretation workflow — PLANNED / NOT TESTED.


## Wave 24: Workers enforce bounded resources and recovery

- Horizon: long-term.

- Outcome: Worker loss, network loss and coordinator restart preserve monotonic budgets and clear continuation-versus-restart semantics.

- Entry dependencies: LM-W11-T08, LM-W14-T08, LM-W19-T08.

- Exit evidence: Worker loss, network loss and coordinator restart preserve monotonic budgets and clear continuation-versus-restart semantics.

- Assigned tasks (8): LM-W24-T01, LM-W24-T02, LM-W24-T03, LM-W24-T04, LM-W24-T05, LM-W24-T06, LM-W24-T07, LM-W24-T08.

  - LM-W24-T01: Define worker leases and admission capabilities — PLANNED / NOT TESTED.

  - LM-W24-T02: Enforce OS-level process and memory limits — PLANNED / NOT TESTED.

  - LM-W24-T03: Enforce storage and wall-time ceilings — PLANNED / NOT TESTED.

  - LM-W24-T04: Deny undeclared network and credential access — PLANNED / NOT TESTED.

  - LM-W24-T05: Make cancellation durable across process failure — PLANNED / NOT TESTED.

  - LM-W24-T06: Prevent duplicate execution publication — PLANNED / NOT TESTED.

  - LM-W24-T07: Quarantine and validate remote output — PLANNED / NOT TESTED.

  - LM-W24-T08: Demonstrate bounded recovery under injected faults — PLANNED / NOT TESTED.


## Wave 25: Portable bundles retain exact lawful conditions

- Horizon: long-term.

- Outcome: Record tested OS/runtime combinations and recovery/inspection limitations from actual artifacts rather than upstream support lists.

- Entry dependencies: LM-W22-T08, LM-W24-T08.

- Exit evidence: Record tested OS/runtime combinations and recovery/inspection limitations from actual artifacts rather than upstream support lists.

- Assigned tasks (8): LM-W25-T01, LM-W25-T02, LM-W25-T03, LM-W25-T04, LM-W25-T05, LM-W25-T06, LM-W25-T07, LM-W25-T08.

  - LM-W25-T01: Version the portable recipe schema — PLANNED / NOT TESTED.

  - LM-W25-T02: Resolve lawful artifact retrieval separately from bundling — PLANNED / NOT TESTED.

  - LM-W25-T03: Bundle complete provenance and negative evidence — PLANNED / NOT TESTED.

  - LM-W25-T04: Verify bundle integrity and atomic construction — PLANNED / NOT TESTED.

  - LM-W25-T05: Inspect bundles without credentials or backend — PLANNED / NOT TESTED.

  - LM-W25-T06: Replay supported computations in a fresh environment — PLANNED / NOT TESTED.

  - LM-W25-T07: Preserve evidence through schema migration — PLANNED / NOT TESTED.

  - LM-W25-T08: Publish cross-environment bundle compatibility evidence — PLANNED / NOT TESTED.


## Wave 26: Cross-device comparisons preserve regressions

- Horizon: long-term.

- Outcome: State which recipes transfer, fail or remain inconclusive within tested environments and retain contrary evidence and capability limits.

- Entry dependencies: LM-W14-T08, LM-W25-T08.

- Exit evidence: State which recipes transfer, fail or remain inconclusive within tested environments and retain contrary evidence and capability limits.

- Assigned tasks (8): LM-W26-T01, LM-W26-T02, LM-W26-T03, LM-W26-T04, LM-W26-T05, LM-W26-T06, LM-W26-T07, LM-W26-T08.

  - LM-W26-T01: Define an eligible replication family — PLANNED / NOT TESTED.

  - LM-W26-T02: Admit the second environment explicitly — PLANNED / NOT TESTED.

  - LM-W26-T03: Probe cross-backend output and stop semantics — PLANNED / NOT TESTED.

  - LM-W26-T04: Execute matched real replication attempts — PLANNED / NOT TESTED.

  - LM-W26-T05: Compare per-device quality and performance separately — PLANNED / NOT TESTED.

  - LM-W26-T06: Diagnose non-transfer using observed evidence — PLANNED / NOT TESTED.

  - LM-W26-T07: Reproduce packaging and recovery on the second device — PLANNED / NOT TESTED.

  - LM-W26-T08: Publish honest transfer and failure findings — PLANNED / NOT TESTED.


## Wave 27: Measurement review governs supported releases

- Horizon: long-term.

- Outcome: Use review findings, reproduction gaps and resource evidence to choose the next outcome; postpone unsupported scale and exploratory promises.

- Entry dependencies: LM-W23-T08, LM-W26-T08.

- Exit evidence: Use review findings, reproduction gaps and resource evidence to choose the next outcome; postpone unsupported scale and exploratory promises.

- Assigned tasks (8): LM-W27-T01, LM-W27-T02, LM-W27-T03, LM-W27-T04, LM-W27-T05, LM-W27-T06, LM-W27-T07, LM-W27-T08.

  - LM-W27-T01: Establish qualified measurement review criteria — PLANNED / NOT TESTED.

  - LM-W27-T02: Audit representative raw-to-report claims — PLANNED / NOT TESTED.

  - LM-W27-T03: Review lawful distribution and notices — PLANNED / NOT TESTED.

  - LM-W27-T04: Record supported environment release evidence — PLANNED / NOT TESTED.

  - LM-W27-T05: Maintain correction and retraction provenance — PLANNED / NOT TESTED.

  - LM-W27-T06: Reconcile native plan and repository status — PLANNED / NOT TESTED.

  - LM-W27-T07: Publish a maintainer-approved bounded preview — PLANNED / NOT TESTED.

  - LM-W27-T08: Decide the next evidence-driven scope increment — PLANNED / NOT TESTED.


## Wave 28: Reviewed recipes become reproducible local experiments

- Horizon: 0.2.

- Outcome: Researchers configure an admitted CPU recipe without editing constants, preserve the frozen v1 contract and retain every new measured or failed attempt.

- Entry dependencies: LM-W01-T08, LM-W02-T08, LM-W03-T08.

- Exit evidence: Package exact recipe, source/runtime identities, full offered population, actual model observations, adverse attempts, replay checks and runbook; report a scoped gain/null/failure according to the frozen rules and label the artifact local until public and external gates are independently satisfied.

- Assigned tasks (8): LM-W28-T01, LM-W28-T02, LM-W28-T03, LM-W28-T04, LM-W28-T05, LM-W28-T06, LM-W28-T07, LM-W28-T08.

  - LM-W28-T01: Freeze a selected CPU recipe independently of legacy constants — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W28-T02: Regenerate bounded v2 synthetic recipe populations — IN PROGRESS / AUTOMATED PASS.

  - LM-W28-T03: Dispatch recipe versions without weakening historical validation — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W28-T04: Use one frozen paired schedule across run and resume — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W28-T05: Reconcile selected profile settings with native observations — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W28-T06: Separate development feasibility from frozen v2 measurement — IN PROGRESS / AUTOMATED PASS.

  - LM-W28-T07: Prove new-recipe interruption and legacy readback together — IN PROGRESS / RUNTIME VERIFIED.

  - LM-W28-T08: Assemble a useful local 0.2 recipe result — IN PROGRESS / IMPLEMENTED.


## Wave 29: Researchers audit compatible CPU evidence without running models

- Horizon: 0.4.

- Outcome: An offline local workbench explains comparison eligibility and observed disagreements from immutable source records while keeping resource, privacy and authenticity limits explicit.

- Entry dependencies: LM-W28-T08, LM-W06-T08.

- Exit evidence: Demonstrate the integrated 0.2 to 0.3 to 0.4 workflow using exact local artifacts and actual observations; preserve original v1/v2 evidence, quality failures and complete costs; list unresolved public, qualified-human and external-reproduction gates instead of marking a public release complete.

- Assigned tasks (8): LM-W29-T01, LM-W29-T02, LM-W29-T03, LM-W29-T04, LM-W29-T05, LM-W29-T06, LM-W29-T07, LM-W29-T08.

  - LM-W29-T01: Validate finalized CPU bundles before offline inspection — IN PROGRESS / AUTOMATED PASS.

  - LM-W29-T02: Group offline comparisons by compatible recipe family — IN PROGRESS / AUTOMATED PASS.

  - LM-W29-T03: Explain request-level disagreement from retained records — IN PROGRESS / AUTOMATED PASS.

  - LM-W29-T04: Keep queued-batch and paced-serving interpretations distinct — IN PROGRESS / AUTOMATED PASS.

  - LM-W29-T05: Expose inherited costs and scoped probe evidence in the reader — IN PROGRESS / AUTOMATED PASS.

  - LM-W29-T06: Produce portable inert inspection artifacts from the catalog — IN PROGRESS / AUTOMATED PASS.

  - LM-W29-T07: Verify offline navigation and rejection paths on actual artifacts — IN PROGRESS / AUTOMATED PASS.

  - LM-W29-T08: Assemble the local 0.4 researcher evidence workflow — IN PROGRESS / IMPLEMENTED.


## Wave 30: Researchers execute a bounded proposal through the real product

- Horizon: 1.0.

- Outcome: An externally documented proposal-to-implementation-to-real-study workflow retains independent quality, full costs, recovery and reproducible export before investigator dispatch.

- Entry dependencies: LM-F03.

- Exit evidence: Actual root-demonstrated usable workflow with admitted resources, immutable identities, numerical/quality gates, all attempts, bounded execution, persistence/recovery and inspection/export/rerun evidence. Acceptance is unmet until retained runtime outputs exist.

- Assigned tasks (8): LM-W30-T01, LM-W30-T02, LM-W30-T03, LM-W30-T04, LM-W30-T05, LM-W30-T06, LM-W30-T07, LM-W30-T08.

  - LM-W30-T01: Catalog research mechanisms with actionable rights and evidence — AUTOMATED PASS / AUTOMATED PASS.

  - LM-W30-T02: Admit bounded model workload and candidate capabilities — RUNTIME VERIFIED / RUNTIME VERIFIED.

  - LM-W30-T03: Check mechanism compositions and strong comparators — RUNTIME VERIFIED / RUNTIME VERIFIED.

  - LM-W30-T04: Specify a causal candidate study with a decisive falsifier — RUNTIME VERIFIED / RUNTIME VERIFIED.

  - LM-W30-T05: Freeze independent quality and complete experiment accounting — RUNTIME VERIFIED / RUNTIME VERIFIED.

  - LM-W30-T06: Freeze and verify candidate study and evaluation artifacts — RUNTIME VERIFIED / RUNTIME VERIFIED.

  - LM-W30-T07: Implement and execute an admitted bounded candidate through the platform — RUNTIME VERIFIED / RUNTIME VERIFIED.

  - LM-W30-T08: Demonstrate the external researcher workflow before investigations — RUNTIME VERIFIED / RUNTIME VERIFIED.


## Wave 31: Three substantive studies and a reproducible v1 release candidate

- Horizon: 1.0.

- Outcome: Three distinct Astra product investigations produce substantive quality-and-cost findings, followed by separate skeptical reproduction, clean package verification and concrete exact-release preparation with approval/public gates separate.

- Entry dependencies: LM-W30-T08.

- Exit evidence: Three substantive reproducible research packages, independent agent review with discrepancies resolved or exposed, actual clean supported package workflow, rights/notices/first-run/release artifacts and explicit remaining approval/public/external/human gates. No overall public release completion is inferred from local preparation.

- Assigned tasks (6): LM-W31-T01, LM-W31-T02, LM-W31-T03, LM-W31-T04, LM-W31-T05, LM-W31-T06.

  - LM-W31-T01: Produce a substantive quality-constrained efficiency study — RUNTIME VERIFIED / RUNTIME VERIFIED.

  - LM-W31-T02: Investigate a substantive candidate with ablations and confirmation — RUNTIME VERIFIED / RUNTIME VERIFIED.

  - LM-W31-T03: Challenge generalization and the full cost of a mechanism — RUNTIME VERIFIED / RUNTIME VERIFIED.

  - LM-W31-T04: Reproduce and skeptically review all three research packages — RUNTIME VERIFIED / RUNTIME VERIFIED.

  - LM-W31-T05: Verify the prepared v1 package in a clean supported environment — RUNTIME VERIFIED / RUNTIME VERIFIED.

  - LM-W31-T06: Prepare exact v1 release artifacts and track approval separately — AUTOMATED PASS / AUTOMATED PASS.


## Publication and access

Native publication status: **NOT PUBLISHED**. 0.1 IS NOT YET RELEASED. Publication must replace this status with the verified versioned public artifact and exact obtain → verify → preflight → run both arms → evaluate → inspect → recover steps. Current supported source instructions are in README.md; no external completion is claimed. The owner-authorized 0.2/0.3/0.4 continuation targets useful local candidates only; no new public artifact or native platform publication has been authorized.

Current project page: 2026-12-08: the native task plan above (legacy project prj_9fed8235f17a02a46fb64411f806a2bc) stays NOT PUBLISHED. The current Tanduna project (prj_59713681936cfeb5562040977615fdca) carries the 12-month roadmap story, has the GitHub repository linked, and has a PUBLISHED task plan (publication tpub_c456877a50d6a3b14288ae598309d4f5, proposal prp_2af9d936995b2735f7702a9a2895abc3, option `yes`) with the ten OPEN quests from tanduna/quests.json in four waves (M2, M3, M4, M5; Q-010 depends on Q-009). Two later wording fixes in tanduna/quests.json are not yet on Tanduna: Q-010 reports NOT_INSTALLED through its health probe instead of the research catalog, and Q-012 lists Mamba/SSM as an architecture. The Q-010 task gets a new version anyway when its base is refreshed after Q-009 merges.


Required destinations: [public roadmap](https://tanduna.com/projects/lean-model-lab/roadmap), [native tasks](https://tanduna.com/p/lean-model-lab/tasks). A prepared export or DISCUSSION proposal is not published or accepted work.
